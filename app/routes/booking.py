from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.booking import Booking
from app.models.event import Event
from app.models.user import User
from app.schemas.booking import BookingCreate
from app.auth.dependencies import get_current_user


router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


@router.post("/")
def create_booking(
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    event = db.query(Event).filter(
        Event.id == booking_data.event_id
    ).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    if booking_data.quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than 0"
        )

    if event.available_tickets < booking_data.quantity:
        raise HTTPException(
            status_code=400,
            detail="Not enough tickets available"
        )

    total_amount = event.price * booking_data.quantity

    booking = Booking(
        user_id=current_user.id,
        event_id=event.id,
        quantity=booking_data.quantity,
        total_amount=total_amount,
        status="CONFIRMED"
    )

    event.available_tickets -= booking_data.quantity

    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {
        "message": "Booking created successfully",
        "booking_id": booking.id,
        "event_id": event.id,
        "quantity": booking.quantity,
        "total_amount": booking.total_amount,
        "remaining_tickets": event.available_tickets
    }

@router.get("/my")
def get_my_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    bookings = db.query(Booking).filter(
        Booking.user_id == current_user.id
    ).all()

    return bookings


@router.delete("/{booking_id}")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.user_id == current_user.id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    if booking.status == "CANCELLED":
        raise HTTPException(
            status_code=400,
            detail="Booking already cancelled"
        )

    event = db.query(Event).filter(
        Event.id == booking.event_id
    ).first()

    event.available_tickets += booking.quantity
    booking.status = "CANCELLED"

    db.commit()

    return {
        "message": "Booking cancelled successfully",
        "booking_id": booking.id,
        "refunded_tickets": booking.quantity
    }

@router.get("/{booking_id}")
def get_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.user_id == current_user.id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return {
        "id": booking.id,
        "user_id": booking.user_id,
        "event_id": booking.event_id,
        "quantity": booking.quantity,
        "total_amount": booking.total_amount,
        "status": booking.status,
        "created_at": booking.created_at
    }