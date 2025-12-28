from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# -----------------------------
# DATABASE URL
# -----------------------------
# Using SQLite (file-based DB)
DATABASE_URL = "sqlite:///./hostel.db"

# -----------------------------
# CREATE ENGINE
# -----------------------------
# connect_args={"check_same_thread": False} is required for SQLite
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# -----------------------------
# CREATE SESSION
# -----------------------------
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# -----------------------------
# BASE CLASS FOR MODELS
# -----------------------------
Base = declarative_base()
