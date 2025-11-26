from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.job import CreateJobRequest, JobResponse, JobListResponse
from app.services.job_manager import JobManager
from app.tasks.celery_tasks import generate_article_task
from typing import Annotated

router = APIRouter()


@router.post("/jobs", response_model=JobResponse, status_code=201)
async def create_job(
    request: CreateJobRequest,
    db: Annotated[AsyncSession, Depends(get_db)]
):
    """Create a new article generation job"""
    job_manager = JobManager(db)
    
    # Create job in database
    job = await job_manager.create_job(request)
    
    # Trigger async job processing
    generate_article_task.delay(job.id)
    
    return job


@router.get("/jobs", response_model=JobListResponse)
async def get_jobs(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: AsyncSession = Depends(get_db)
):
    """Get list of all jobs with pagination"""
    job_manager = JobManager(db)
    jobs, total = await job_manager.get_jobs(page, page_size)
    
    return JobListResponse(
        jobs=jobs,
        total=total,
        page=page,
        page_size=page_size
    )


@router.get("/jobs/{job_id}", response_model=JobResponse)
async def get_job(
    job_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get job details by ID"""
    job_manager = JobManager(db)
    job = await job_manager.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return job


@router.delete("/jobs/{job_id}", status_code=204)
async def delete_job(
    job_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Delete a job"""
    job_manager = JobManager(db)
    deleted = await job_manager.delete_job(job_id)
    
    if not deleted:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return None

