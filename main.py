from fastapi import FastAPI, Header, Response, Cookie
from routers.bookings import router as bookings
from routers.rooms import router as rooms

app = FastAPI(
    title="Hotel Booking API",
    description="API for managing hotel bookings",
    version="1.0.0"
)

app.include_router(bookings)
app.include_router(rooms)


@app.get("/")
def home():
    return {
        "message": "Welcome to Hotel Booking Application API"
    }


@app.get("/client-info")
def get_client_info(
    user_agent: str | None = Header(default=None)
):
    return {
        "message": "Client information received",
        "user_agent": user_agent
    }

@app.get("/client-version")
def get_client_version(
    x_client_version: str | None = Header(default=None)
):
    return {
        "client_version": x_client_version
    }

@app.get("/booking-info")
def booking_info(response: Response):

    response.headers["X-Application-Name"] = "Hotel Booking API"
    response.headers["X-API-Version"] = "1.0"

    return {
        "message": "Booking information"
    }

@app.get("/set-cookie")
def set_booking_cookie(response: Response):

    response.set_cookie(
        key="booking_preference",
        value="deluxe_room",
        max_age=3600,
        httponly=True,
        secure=True,
        samesite="lax"
    )

    return {
        "message": "Cookie has been set"
    }

@app.get("/read-cookie")
def read_booking_cookie(
    booking_preference: str | None = Cookie(default=None)
):
    return {
        "booking_preference": booking_preference
    }

@app.get("/clear-cookie")
def clear_booking_cookie(response: Response):

    response.delete_cookie(
        key="booking_preference"
    )

    return {
        "message": "Booking preference cookie cleared"
    }