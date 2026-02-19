from fastapi import HTTPException
from backend.database import get_db
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend import crud, schemas



router = APIRouter()


@router.post("/", response_model=schemas.GuestOut)
def add_guest(guest: schemas.GuestCreate, db: Session = Depends(get_db)):
    return crud.create_guest(db, guest)


@router.get("/", response_model=list[schemas.GuestOut])
def list_guests(db: Session = Depends(get_db)):
    return crud.get_all_guests(db)


@router.put("/{guest_id}", response_model=schemas.GuestOut)
def update_guest(guest_id: int, guest_update: schemas.GuestUpdate, db: Session = Depends(get_db)):
    updated = crud.update_guest(db, guest_id, guest_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Guest not found")
    return updated


@router.delete("/{guest_id}")
def delete_guest(guest_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_guest(db, guest_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Guest not found")
    return {"message": "Guest deleted successfully"}
