from fastapi import HTTPException
from backend.database import get_db
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend import crud, schemas



router = APIRouter()


@router.post("/", response_model=schemas.BookingOut)
def add_booking(booking: schemas.BookingCreate, db: Session = Depends(get_db)):
    result = crud.create_booking(db, booking)

    if result is None:
        raise HTTPException(status_code=404, detail="Guest or Room not found")

    if result == "room_not_available":
        raise HTTPException(status_code=400, detail="Room is not available")

    if result == "invalid_dates":
        raise HTTPException(status_code=400, detail="Check-out must be after check-in")

    return result


@router.get("/", response_model=list[schemas.BookingOut])
def list_bookings(db: Session = Depends(get_db)):
    return crud.get_all_bookings(db)


@router.put("/{booking_id}/cancel", response_model=schemas.BookingOut)
def cancel_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = crud.cancel_booking(db, booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking


@router.delete("/{booking_id}")
def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_booking(db, booking_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Booking not found")
    return {"message": "Booking deleted successfully"}
