from fastapi import APIRouter, HTTPException, status ,Response
from schemas.booking import BookingCreate, BookingResponse

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)

bookings = [

        {
            "booking_id": 101,
            "room_id": 206,
            "check_in_date": "2027-01-10",
            "check_out_date": "2027-01-15"
        },
        {
            "booking_id": 102,
            "room_id": 205,
            "check_in_date": "2027-01-12",
            "check_out_date": "2027-01-16",
            "number_of_guests": 4,
            "special_request": "add a extra blanket",
            "customer_phone": "9999999"
        },
        {
            "booking_id": 103,
            "room_id": 204,
            "check_in_date": "2027-01-15",
            "check_out_date": "2027-01-18",
            "number_of_guests": 6,
            "special_request": "add a extra pillow",
            "customer_phone": "7610713699"
        },
    {
        "booking_id": 104,
        "room_id": 203,
        "check_in_date": "2027-01-10",
        "check_out_date": "2027-01-15"
    },
    {
        "booking_id": 105,
        "room_id": 202,
        "check_in_date": "2027-01-12",
        "check_out_date": "2027-01-16"
    },
    {
        "booking_id": 106,
        "room_id": 201,
        "check_in_date": "2027-01-15",
        "check_out_date": "2027-01-18"
    }
]


@router.get(
    "/",
    response_model=list[BookingResponse],
    status_code=status.HTTP_200_OK
)
def get_bookings():
    return bookings



@router.get("/search",
            status_code=status.HTTP_200_OK
            )
def search_bookings(room_id: int | None = None):

    if room_id is None:
        return {
            "message": "Please provide a room_id"
        }

    results = [
        booking
        for booking in bookings
        if booking["room_id"] == room_id
    ]

    return {
        "room_id": room_id,
        "results": results
    }


@router.get("/{booking_id}",
            response_model=BookingResponse,
            status_code=status.HTTP_200_OK
            )
def get_booking(booking_id: int):

    for booking in bookings:
        if booking["booking_id"] == booking_id:
            return booking

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Booking with ID {booking_id} does not exist"
    )



@router.post("/", 
             status_code=status.HTTP_201_CREATED, 
             response_model=BookingResponse
             )
def create_booking(booking: BookingCreate):

    new_booking_id = max(
        item["booking_id"] for item in bookings
    ) + 1

    new_booking = {
        "booking_id": new_booking_id,
        **booking.model_dump(mode="json")
    }

    bookings.append(new_booking)

    return new_booking


@router.put("/{booking_id}",response_model=BookingResponse)
def replace_booking(
    booking_id: int,
    updated_booking: BookingCreate
):

    for index, booking in enumerate(bookings):

        if booking["booking_id"] == booking_id:

            replacement = {
                "booking_id": booking_id,
                **updated_booking.model_dump(mode="json")
            }

            bookings[index] = replacement

            return replacement

    return {"message": "Booking not found"}


@router.delete(
    "/{booking_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_booking(booking_id: int):

    for index, booking in enumerate(bookings):
        if booking["booking_id"] == booking_id:
            bookings.pop(index)
            return Response(status_code=204)

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Booking not found"
    )