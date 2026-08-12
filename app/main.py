from fastapi import FastAPI

from app.routes.health import router as health_router
from app.routes.event import router as event_router
from app.routes.booking import router as booking_router
from app.routes.auth import router as auth_router

from app.models.user import User
from app.models.event import Event
from app.models.booking import Booking
app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to Eventify API"}


app.include_router(health_router)
app.include_router(event_router)
app.include_router(booking_router)
app.include_router(auth_router)