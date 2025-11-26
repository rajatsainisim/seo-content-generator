from sqlalchemy import Column, String, Integer, Float, Text, Enum as SQLEnum, DateTime
from app.models.base import BaseModel
import enum


class JobStatus(str, enum.Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class Job(BaseModel):
    __tablename__ = "jobs"
    
    topic = Column(String(500), nullable=False, index=True)
    target_word_count = Column(Integer, default=1500, nullable=False)
    language = Column(String(10), default="en", nullable=False)
    status = Column(SQLEnum(JobStatus), default=JobStatus.PENDING, nullable=False, index=True)
    progress = Column(Integer, default=0, nullable=False)
    current_step = Column(String(100), nullable=True)
    serp_data = Column(Text, nullable=True)  # JSON stored as text
    outline = Column(Text, nullable=True)  # JSON stored as text
    quality_score = Column(Float, nullable=True)
    error_message = Column(Text, nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)

