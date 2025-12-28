Hostel Room Allocation System API
Overview

This is a Backend API for a Hostel Room Allocation System built using FastAPI and Python.
It allows admins to manage students, rooms, and room allocation, with secure JWT authentication for users.

Features

User Authentication: Register and login with JWT tokens.

Student Management: Add and list students.

Room Management: Create, read, update, and delete rooms.

Room Allocation: Allocate and deallocate rooms to students.

Database: Uses SQLite with SQLAlchemy ORM.

Interactive API Docs: Swagger UI available at /docs.

Tech Stack

Backend Framework: FastAPI

Database: SQLite (via SQLAlchemy ORM)

Authentication: JWT (JSON Web Tokens)

Python Packages: Pydantic, Passlib, python-jose

Project Structure
Hostel-Room-Allocation/
│
├─ main.py           # API routes
├─ models.py         # Database models
├─ crud.py           # Database operations
├─ auth.py           # JWT & password handling
├─ database.py       # Database connection
├─ schemas.py        # Pydantic request/response models
├─ requirements.txt  # Dependencies
└─ README.md         # Project documentation

Installation & Setup

Clone the repository

git clone <your-repo-url>
cd Hostel-Room-Allocation


Create a virtual environment

python -m venv venv


Activate the virtual environment

# Windows PowerShell
.\venv\Scripts\Activate.ps1

# If using CMD
venv\Scripts\activate.bat


Install dependencies

pip install -r requirements.txt


Run the FastAPI server

uvicorn main:app --reload


Open Swagger UI

http://127.0.0.1:8000/docs

API Endpoints

User Authentication

POST /register → Register a new user

POST /login → Login and get JWT token

Students

POST /students → Add a student

GET /students → List all students

Rooms

POST /rooms → Create a room

GET /rooms → List all rooms

PUT /rooms/{id} → Update a room

DELETE /rooms/{id} → Delete a room

Room Allocation

POST /allocate/{student_id}/{room_id} → Allocate a room

PUT /deallocate/{student_id} → Deallocate a room

Future Enhancements

Add role-based access (Admin vs Student).

Use PostgreSQL/MySQL instead of SQLite.

Add email notifications for room allocation.

Integrate frontend for a full-stack application.

Author

MAHI

Email: themahi2005@gmail.com

LinkedIn : www.linkedin.com/in/mahi-185ba5354

GitHub: https://github.com/maahhhiii