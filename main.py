from fastapi import FastAPI
from schemas.booking import BookingCreate, BookingResponse

app = FastAPI(
    title="Hotel Booking API",
    description="API for managing hotel bookings",
    version="1.0.0"
)


bookings = [
    {
        "booking_id": 101,
        "room_id": 201,
        "check_in_date": "2027-01-10",
        "check_out_date": "2027-01-15"
    },
    {
        "booking_id": 102,
        "room_id": 202,
        "check_in_date": "2027-01-12",
        "check_out_date": "2027-01-16",
        "number_of_guests": 4,
        "special_request": "add a extra blanket",
        "customer_phone": "9999999"
    },
    {
        "booking_id": 103,
        "room_id": 201,
        "check_in_date": "2027-01-15",
        "check_out_date": "2027-01-18",
        "number_of_guests": 6,
        "special_request": "add a extra pillow",
        "customer_phone": "7610713699"
    }
]



@app.get("/")
def home():
    return {
        "message": "Welcome to Hotel Booking Application API"
    }



@app.get(
    "/bookings",
    response_model=list[BookingResponse]
)
def get_bookings():
    return bookings


@app.get(
    "/bookings/{booking_id}",
    response_model=BookingResponse
)
def get_booking(booking_id: int):
    for booking in bookings:
        if booking["booking_id"] == booking_id:
            return booking

    return {"message": "Booking not found"}

# @app.get("/bookings/{booking_id}")
# def get_booking(booking_id: int):

#     for booking in bookings:
#         if booking["booking_id"] == booking_id:
#             return booking

#     return {
#         "message": "Booking not found"
#     }


@app.get("/search")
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


@app.post(
    "/bookings",
    response_model=BookingResponse,
    status_code=201
)
def create_booking(booking: BookingCreate):

    new_booking_id = max(
        item["booking_id"] for item in bookings
    ) + 1

    new_booking = {
        "booking_id": new_booking_id,
        **booking.model_dump(mode="json"),
        "internal_note": "Internal application note"
    }

    bookings.append(new_booking)

    return new_booking

   



