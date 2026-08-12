# Eventify API

A backend REST API for managing events, users, authentication, and ticket bookings.

## Features

- User registration and login
- JWT-based authentication
- Password hashing
- Protected API routes
- Event creation and retrieval
- Ticket booking
- Ticket availability management
- Booking history
- Booking cancellation
- Automatic ticket refund after cancellation
- Admin authorization
- PostgreSQL/SQLAlchemy database integration
- Alembic database migrations
- Interactive Swagger API documentation

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- JWT
- Pydantic
- Alembic
- Uvicorn

## Project Structure

```text
eventify-api/
│
├── app/
│   ├── auth/
│   │   ├── dependencies.py
│   │   └── utils.py
│   │
│   ├── database/
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── event.py
│   │   └── booking.py
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   ├── event.py
│   │   ├── booking.py
│   │   └── health.py
│   │
│   ├── schemas/
│   │   ├── auth.py
│   │   ├── event.py
│   │   └── booking.py
│   │
│   └── main.py
│
├── migration/
├── .env
├── .gitignore
├── requirements.txt
└── README.md