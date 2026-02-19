from fastapi import HTTPException

from backend.database import get_db
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend import crud, schemas



router = APIRouter()


@router.post("/", response_model=schemas.RoomOut)
def add_room(room: schemas.RoomCreate, db: Session = Depends(get_db)):
    return crud.create_room(db, room)


@router.get("/", response_model=list[schemas.RoomOut])
def list_rooms(db: Session = Depends(get_db)):
    return crud.get_all_rooms(db)


@router.put("/{room_id}", response_model=schemas.RoomOut)
def update_room(room_id: int, room_update: schemas.RoomUpdate, db: Session = Depends(get_db)):
    updated = crud.update_room(db, room_id, room_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Room not found")
    return updated


@router.delete("/{room_id}")
def delete_room(room_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_room(db, room_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Room not found")
    return {"message": "Room deleted successfully"}
