from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from models import User, Student, Room
from schemas import UserCreate, UserLogin, Token, StudentCreate, RoomCreate
from auth import verify_password, create_access_token
import crud

# -----------------------------
# CREATE DATABASE TABLES
# -----------------------------
Base.metadata.create_all(bind=engine)

# -----------------------------
# FASTAPI INSTANCE
# -----------------------------
app = FastAPI(title="Hostel Room Allocation System API")

# -----------------------------
# DEPENDENCY TO GET DB SESSION
# -----------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -----------------------------
# HOME ROUTE
# -----------------------------
@app.get("/")
def home():
    return {"message": "Welcome to Hostel Room Allocation System API"}

# -----------------------------
# AUTHENTICATION ROUTES
# -----------------------------
@app.post("/register", response_model=Token)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    new_user = crud.create_user(db, user.username, user.email, user.password)
    token = create_access_token({"sub": new_user.username})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/login", response_model=Token)
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, user.username)
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": db_user.username})
    return {"access_token": token, "token_type": "bearer"}

# -----------------------------
# STUDENT CRUD
# -----------------------------
@app.post("/students")
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student.name, student.email)

@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)

# -----------------------------
# ROOM CRUD
# -----------------------------
@app.post("/rooms")
def create_room(room: RoomCreate, db: Session = Depends(get_db)):
    return crud.create_room(db, room.room_number, room.capacity)

@app.get("/rooms")
def get_rooms(db: Session = Depends(get_db)):
    return crud.get_rooms(db)

@app.put("/rooms/{room_id}")
def update_room(room_id: int, room: RoomCreate, db: Session = Depends(get_db)):
    updated_room = crud.update_room(db, room_id, room.room_number, room.capacity)
    if not updated_room:
        raise HTTPException(status_code=404, detail="Room not found")
    return updated_room

@app.delete("/rooms/{room_id}")
def delete_room(room_id: int, db: Session = Depends(get_db)):
    deleted_room = crud.delete_room(db, room_id)
    if not deleted_room:
        raise HTTPException(status_code=404, detail="Room not found")
    return {"detail": "Room deleted"}

# -----------------------------
# ROOM ALLOCATION / DEALLOCATION
# -----------------------------
@app.post("/allocate/{student_id}/{room_id}")
def allocate_room(student_id: int, room_id: int, db: Session = Depends(get_db)):
    result = crud.allocate_room(db, student_id, room_id)
    if not result:
        raise HTTPException(status_code=404, detail="Student or Room not found / Room unavailable")
    return {"detail": f"Room {result['room'].room_number} allocated to {result['student'].name}"}

@app.put("/deallocate/{student_id}")
def deallocate_room(student_id: int, db: Session = Depends(get_db)):
    result = crud.deallocate_room(db, student_id)
    if not result:
        raise HTTPException(status_code=404, detail="Student not found or no room allocated")
    return {"detail": f"Room {result['room'].room_number} deallocated from {result['student'].name}"}
