from sqlalchemy import Column, Integer, Date, String

from database.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    room_id = Column(Integer, nullable=False)

    check_in_date = Column(Date, nullable=False)

    check_out_date = Column(Date, nullable=False)

    number_of_guests = Column(Integer, nullable=False)

    status = Column(
        String,
        nullable=False,
        default="PENDING"
    )