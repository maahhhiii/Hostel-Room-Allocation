from pydantic import BaseModel, EmailStr

# -----------------------------
# USER SCHEMAS
# -----------------------------
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

# -----------------------------
# STUDENT SCHEMAS
# -----------------------------
class StudentCreate(BaseModel):
    name: str
    email: EmailStr

class StudentOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    room_id: int | None

    class Config:
        orm_mode = True

# -----------------------------
# ROOM SCHEMAS
# -----------------------------
class RoomCreate(BaseModel):
    room_number: str
    capacity: int

class RoomOut(BaseModel):
    id: int
    room_number: str
    capacity: int
    is_available: bool

    class Config:
        orm_mode = True
