from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.event import Event
from app.schemas.event import EventCreate, EventResponse
from app.auth.dependencies import get_admin_user
router = APIRouter(prefix="/events", tags=["Events"])


@router.post("/", response_model=EventResponse)
def create_event(
    event_data: EventCreate,
    db: Session = Depends(get_db),
    admin_user = Depends(get_admin_user)
):
    new_event = Event(
        title=event_data.title,
        description=event_data.description,
        location=event_data.location,
        start_time=event_data.start_time,
        total_tickets=event_data.total_tickets,
        available_tickets=event_data.total_tickets,
        price=event_data.price
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


@router.get("/", response_model=list[EventResponse])
def get_events(db: Session = Depends(get_db)):
    events = db.query(Event).all()
    return events

@router.get("/{event_id}", response_model=EventResponse)
def get_event(event_id: int, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return event


@router.put("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int,
    event_data: EventCreate,
    db: Session = Depends(get_db),
    admin_user = Depends(get_admin_user)
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    ticket_difference = (
        event_data.total_tickets - event.total_tickets
    )

    event.title = event_data.title
    event.description = event_data.description
    event.location = event_data.location
    event.start_time = event_data.start_time
    event.total_tickets = event_data.total_tickets
    event.available_tickets += ticket_difference
    event.price = event_data.price

    if event.available_tickets < 0:
        raise HTTPException(
            status_code=400,
            detail="Cannot reduce total tickets below tickets already booked"
        )

    db.commit()
    db.refresh(event)

    return event


@router.delete("/{event_id}")
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    admin_user = Depends(get_admin_user)
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    db.delete(event)
    db.commit()

    return {
        "message": "Event deleted successfully"
    }