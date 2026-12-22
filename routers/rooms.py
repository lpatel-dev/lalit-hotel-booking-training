from fastapi import APIRouter, HTTPException, status

router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)

rooms = [
    {
        "room_id": 201,
        "hotel_name": "Grand Palace",
        "room_type": "Deluxe",
        "price_per_night": 2500
    },
    {
        "room_id": 202,
        "hotel_name": "City Comfort",
        "room_type": "Standard",
        "price_per_night": 1800
    },
    {
        "room_id": 203,
        "hotel_name": "Grand Palace",
        "room_type": "Suite",
        "price_per_night": 4000
    }
]


@router.get("/")
def get_rooms():
    return rooms


@router.get("/{room_id}")
def get_room(room_id: int):

    for room in rooms:
        if room["room_id"] == room_id:
            return room

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Room not found"
    )