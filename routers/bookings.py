from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from database.database import get_db
from models.booking import Booking
from schemas.booking import (
    BookingCreate,
    BookingOut,
    BookingListOut,
    BookingUpdate,
    BookingPatch
)

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)

@router.get(
    "/",
    response_model=BookingListOut
)
def get_bookings(
    db: Session = Depends(get_db)
):
    bookings = db.query(Booking).all()

    return {
        "total": len(bookings),
        "bookings": bookings
    }

@router.post(
    "/",
    response_model=BookingOut,
    status_code=status.HTTP_201_CREATED
)
def create_booking(
    booking_data: BookingCreate,
    db: Session = Depends(get_db)
):
    new_booking = Booking(
        **booking_data.model_dump()
    )

    db.add(new_booking)

    db.commit()

    db.refresh(new_booking)

    return new_booking


@router.get(
    "/{booking_id}",
    response_model=BookingOut
)
def get_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )

    return booking


@router.put(
    "/{booking_id}",
    response_model=BookingOut
)
def update_booking(
    booking_id: int,
    booking_data: BookingUpdate,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )

    update_data = booking_data.model_dump()

    for field, value in update_data.items():
        setattr(booking, field, value)

    db.commit()

    db.refresh(booking)

    return booking

@router.patch(
    "/{booking_id}",
    response_model=BookingOut
)
def patch_booking(
    booking_id: int,
    booking_data: BookingPatch,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )

    patch_data = booking_data.model_dump(
        exclude_unset=True
    )

    if not patch_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields provided for update"
        )



    new_check_in = patch_data.get(
    "check_in_date",
    booking.check_in_date
    )

    new_check_out = patch_data.get(
    "check_out_date",
    booking.check_out_date
    )

    if new_check_out <= new_check_in:
        raise HTTPException(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        detail="Check-out must be after check-in"
        )
    for field, value in patch_data.items():
        if value is None:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"{field} cannot be null"
            )

        setattr(booking, field, value)

    db.commit()

    db.refresh(booking)

    return booking

@router.delete(
    "/{booking_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Booking not found"
        )

    db.delete(booking)

    db.commit()

    return None
