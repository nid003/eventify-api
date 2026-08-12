from datetime import datetime
from pydantic import BaseModel


class EventCreate(BaseModel):
    title: str
    description: str | None = None
    location: str
    start_time: datetime
    total_tickets: int
    price: float


class EventResponse(BaseModel):
    id: int
    title: str
    description: str | None
    location: str
    start_time: datetime
    total_tickets: int
    available_tickets: int
    price: float

    class Config:
        from_attributes = True