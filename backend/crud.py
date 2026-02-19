
from datetime import date
from sqlalchemy.orm import Session
from backend import models, schemas



def create_room(db: Session, room: schemas.RoomCreate):
    db_room = models.Room(**room.model_dump())
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room


def get_all_rooms(db: Session):
    return db.query(models.Room).all()


def get_room_by_id(db: Session, room_id: int):
    return db.query(models.Room).filter(models.Room.id == room_id).first()


def update_room(db: Session, room_id: int, room_update: schemas.RoomUpdate):
    room = get_room_by_id(db, room_id)
    if not room:
        return None

    data = room_update.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(room, key, value)

    db.commit()
    db.refresh(room)
    return room


def delete_room(db: Session, room_id: int):
    room = get_room_by_id(db, room_id)
    if not room:
        return None
    db.delete(room)
    db.commit()
    return room



def create_guest(db: Session, guest: schemas.GuestCreate):
    db_guest = models.Guest(**guest.model_dump())
    db.add(db_guest)
    db.commit()
    db.refresh(db_guest)
    return db_guest


def get_all_guests(db: Session):
    return db.query(models.Guest).all()


def get_guest_by_id(db: Session, guest_id: int):
    return db.query(models.Guest).filter(models.Guest.id == guest_id).first()


def update_guest(db: Session, guest_id: int, guest_update: schemas.GuestUpdate):
    guest = get_guest_by_id(db, guest_id)
    if not guest:
        return None

    data = guest_update.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(guest, key, value)

    db.commit()
    db.refresh(guest)
    return guest


def delete_guest(db: Session, guest_id: int):
    guest = get_guest_by_id(db, guest_id)
    if not guest:
        return None
    db.delete(guest)
    db.commit()
    return guest


# ------------------- BOOKINGS -------------------
def calculate_total_price(price_per_night: float, check_in: date, check_out: date):
    nights = (check_out - check_in).days
    if nights <= 0:
        return None
    return nights * price_per_night


def create_booking(db: Session, booking: schemas.BookingCreate):
    guest = get_guest_by_id(db, booking.guest_id)
    room = get_room_by_id(db, booking.room_id)

    if not guest or not room:
        return None

    if room.status != "available":
        return "room_not_available"

    total_price = calculate_total_price(room.price_per_night, booking.check_in, booking.check_out)
    if total_price is None:
        return "invalid_dates"

    db_booking = models.Booking(
        guest_id=booking.guest_id,
        room_id=booking.room_id,
        check_in=booking.check_in,
        check_out=booking.check_out,
        total_price=total_price,
        status="active"
    )

    room.status = "occupied"

    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking


def get_all_bookings(db: Session):
    return db.query(models.Booking).all()


def get_booking_by_id(db: Session, booking_id: int):
    return db.query(models.Booking).filter(models.Booking.id == booking_id).first()


def cancel_booking(db: Session, booking_id: int):
    booking = get_booking_by_id(db, booking_id)
    if not booking:
        return None

    booking.status = "cancelled"
    booking.room.status = "available"

    db.commit()
    db.refresh(booking)
    return booking


def delete_booking(db: Session, booking_id: int):
    booking = get_booking_by_id(db, booking_id)
    if not booking:
        return None

    booking.room.status = "available"
    db.delete(booking)
    db.commit()
    return booking
