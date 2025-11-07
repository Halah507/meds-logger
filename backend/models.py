from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

DB_URL = "sqlite:///database.db"
engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class Medication(Base):
    __tablename__ = "medications"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    strength = Column(String(60))
    route = Column(String(40))
    instructions = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    doses = relationship("DoseLog", back_populates="med", cascade="all, delete-orphan")

class DoseLog(Base):
    __tablename__ = "dose_logs"
    id = Column(Integer, primary_key=True)
    med_id = Column(Integer, ForeignKey("medications.id"), nullable=False)
    dose_amount = Column(Float)
    dose_unit = Column(String(20))
    taken_at = Column(DateTime, default=datetime.utcnow)
    note = Column(Text)
    med = relationship("Medication", back_populates="doses")

def init_db():
    Base.metadata.create_all(engine)
