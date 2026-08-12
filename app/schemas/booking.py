from datetime import datetime
from pydantic import BaseModel, Field

class BookingCreate(BaseModel):
    event_id: int
    quantity: int = Field(gt=0)


class BookingResponse(BaseModel):
    id: int
    user_id: int
    event_id: int
    quantity: int
    total_amount: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class BookingCreate(BaseModel):
    event_id: int
    quantity: int