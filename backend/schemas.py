from pydantic import BaseModel, EmailStr
from datetime import date



class RoomBase(BaseModel):
    room_number: str
    room_type: str
    price_per_night: float


class RoomCreate(RoomBase):
    pass


class RoomUpdate(BaseModel):
    room_type: str | None = None
    price_per_night: float | None = None
    status: str | None = None


class RoomOut(RoomBase):
    id: int
    status: str

    class Config:
        from_attributes = True



class GuestBase(BaseModel):
    full_name: str
    phone: str
    email: EmailStr


class GuestCreate(GuestBase):
    pass


class GuestUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    email: EmailStr | None = None


class GuestOut(GuestBase):
    id: int

    class Config:
        from_attributes = True



class BookingBase(BaseModel):
    guest_id: int
    room_id: int
    check_in: date
    check_out: date


class BookingCreate(BookingBase):
    pass


class BookingOut(BookingBase):
    id: int
    total_price: float
    status: str
    guest: GuestOut
    room: RoomOut

    class Config:
        from_attributes = True
