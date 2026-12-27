
# Student Management API

A REST API built using Python, FastAPI, SQLAlchemy, and SQLite to manage student records.

## Features

- Add a student
- View all students
- View student by ID
- Update student details
- Delete a student
- Email validation
- Duplicate email prevention
- SQLite database integration

## Technologies

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home |
| POST | /students/ | Add student |
| GET | /students/ | Get all students |
| GET | /students/{id} | Get student |
| PUT | /students/{id} | Update student |
| DELETE | /students/{id} | Delete student |

## Run Locally

Install dependencies:

    pip install -r requirements.txt

Start the server:

    uvicorn main:app --reload

Open API documentation:

    http://127.0.0.1:8000/docs
