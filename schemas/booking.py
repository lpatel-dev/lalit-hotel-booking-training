
from datetime import date
from pydantic import BaseModel, ConfigDict, Field, model_validator

class BookingCreate(BaseModel):
    room_id: int = Field(gt=0)

    check_in_date: date

    check_out_date: date

    number_of_guests: int = Field(gt=0)

    @model_validator(mode="after")
    def validate_dates(self):
        if self.check_out_date <= self.check_in_date:
            raise ValueError(
                "Check-out must be after check-in"
            )

        return self


class BookingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    room_id: int
    check_in_date: date
    check_out_date: date
    number_of_guests: int
    status: str

class BookingListOut(BaseModel):
    total: int
    bookings: list[BookingOut]

class BookingUpdate(BookingCreate):
    pass

class BookingPatch(BaseModel):
    room_id: int | None = Field(default=None, gt=0)
    check_in_date: date | None = None
    check_out_date: date | None = None
    number_of_guests: int | None = Field(default=None, gt=0)

    @model_validator(mode="after")
    def validate_dates(self):
        if (
            self.check_in_date is not None
            and self.check_out_date is not None
            and self.check_out_date <= self.check_in_date
        ):
            raise ValueError("Check-out must be after check-in")

        return self
