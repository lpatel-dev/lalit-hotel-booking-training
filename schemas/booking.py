from datetime import date
from pydantic import BaseModel, Field, model_validator,ConfigDict

    

class GuestDetails(BaseModel):
    model_config = ConfigDict(extra="forbid")
    full_name: str = Field(min_length=2, max_length=100)
    email: str
    phone: str = Field(min_length=7, max_length=20)


class BookingCreate(BaseModel):
    room_id: int = Field(gt=0)

    check_in_date: date

    check_out_date: date
    
    number_of_guests: int = Field(
        default=1,
        ge=1,
        le=10
    )
    # customer_name: str = Field(min_length=3, max_length=50)


    special_request: str | None = Field(
        default=None,
        max_length=200
    )
    guest: GuestDetails

    @model_validator(mode="after")
    def validate_dates(self):
        if self.check_out_date <= self.check_in_date:
            raise ValueError("Check-out date must be after check-in date")

        return self

class BookingResponse(BaseModel):
    booking_id: int
    room_id: int
    check_in_date: date
    check_out_date: date

    guest: GuestDetails | None = None
