
from datetime import date

from pydantic import BaseModel, Field


class BookingCreate(BaseModel):
    room_id: int = Field(gt=0)

    check_in_date: date

    check_out_date: date

    number_of_guests: int = Field(
        default=1,
        ge=1,
        le=10
    )

    special_request: str | None = Field(
        default=None,
        max_length=200
    )
