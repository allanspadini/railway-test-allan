import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("RAILWAY_DATABASE_PATH", "sqlite:///./portal.db")

if DATABASE_URL.startswith("sqlite:///"):
    # Extract the file path, removing 'sqlite:///'
    db_path = DATABASE_URL.replace("sqlite:///", "")
    # Provide an absolute path if it was e.g., sqlite:////app/data...
    if db_path.startswith("/"):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
