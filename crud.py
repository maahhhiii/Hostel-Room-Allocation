from sqlalchemy.orm import Session
from models import User, Student, Room
from auth import hash_password

# -----------------------------
# USER CRUD
# -----------------------------
def create_user(db: Session, username: str, email: str, password: str, is_admin: bool = False):
    hashed_password = hash_password(password)
    db_user = User(username=username, email=email, password=hashed_password, is_admin=is_admin)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

# -----------------------------
# STUDENT CRUD
# -----------------------------
def create_student(db: Session, name: str, email: str):
    student = Student(name=name, email=email)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

def get_students(db: Session):
    return db.query(Student).all()

def get_student_by_id(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()

# -----------------------------
# ROOM CRUD
# -----------------------------
def create_room(db: Session, room_number: str, capacity: int):
    room = Room(room_number=room_number, capacity=capacity)
    db.add(room)
    db.commit()
    db.refresh(room)
    return room

def get_rooms(db: Session):
    return db.query(Room).all()

def get_room_by_id(db: Session, room_id: int):
    return db.query(Room).filter(Room.id == room_id).first()

def update_room(db: Session, room_id: int, room_number: str, capacity: int):
    room = db.query(Room).filter(Room.id == room_id).first()
    if room:
        room.room_number = room_number
        room.capacity = capacity
        db.commit()
        db.refresh(room)
    return room

def delete_room(db: Session, room_id: int):
    room = db.query(Room).filter(Room.id == room_id).first()
    if room:
        db.delete(room)
        db.commit()
    return room

# -----------------------------
# ROOM ALLOCATION
# -----------------------------
def allocate_room(db: Session, student_id: int, room_id: int):
    student = get_student_by_id(db, student_id)
    room = get_room_by_id(db, room_id)
    if not student or not room or not room.is_available:
        return None
    student.room_id = room.id
    room.is_available = False
    db.commit()
    db.refresh(student)
    db.refresh(room)
    return {"student": student, "room": room}

def deallocate_room(db: Session, student_id: int):
    student = get_student_by_id(db, student_id)
    if not student or not student.room_id:
        return None
    room = get_room_by_id(db, student.room_id)
    student.room_id = None
    room.is_available = True
    db.commit()
    db.refresh(student)
    db.refresh(room)
    return {"student": student, "room": room}
