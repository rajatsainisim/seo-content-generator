from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum


class JobStatus(str, Enum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class CreateJobRequest(BaseModel):
    topic: str = Field(..., min_length=5, max_length=500, description="Topic or primary keyword")
    target_word_count: Optional[int] = Field(1500, ge=500, le=5000, description="Target word count")
    language: Optional[str] = Field("en", min_length=2, max_length=10, description="Language code")


class JobResponse(BaseModel):
    id: str
    topic: str
    target_word_count: int
    language: str
    status: JobStatus
    progress: int
    current_step: Optional[str] = None
    quality_score: Optional[float] = None
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class JobListResponse(BaseModel):
    jobs: list[JobResponse]
    total: int
    page: int
    page_size: int

