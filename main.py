from fastapi import FastAPI, Depends
from routers.bookings import router as bookings
from routers.rooms import router as rooms
from sqlalchemy import text
from sqlalchemy.orm import Session
from database.database import get_db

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
@app.get("/db-check")
def check_database(db: Session = Depends(get_db)):

    result = db.execute(text("SELECT 1"))

    return {
        "message": "Database connection successful",
        "result": result.scalar()
    }
