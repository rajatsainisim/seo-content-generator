from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from app.models.job import Job, JobStatus
from app.models.article import Article
from app.schemas.job import CreateJobRequest, JobResponse, JobListResponse
from app.utils.helpers import safe_json_dumps, safe_json_loads
from typing import List, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class JobManager:
    """Manages job lifecycle and database operations"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_job(self, request: CreateJobRequest) -> Job:
        """Create a new job"""
        job = Job(
            topic=request.topic,
            target_word_count=request.target_word_count or 1500,
            language=request.language or "en",
            status=JobStatus.PENDING,
            progress=0
        )
        
        self.db.add(job)
        await self.db.commit()
        await self.db.refresh(job)
        
        logger.info(f"Created job {job.id} for topic: {request.topic}")
        return job
    
    async def get_job(self, job_id: str) -> Optional[Job]:
        """Get job by ID"""
        result = await self.db.execute(
            select(Job).where(Job.id == job_id)
        )
        return result.scalar_one_or_none()
    
    async def get_jobs(self, page: int = 1, page_size: int = 10) -> tuple[List[Job], int]:
        """Get paginated list of jobs"""
        # Get total count
        count_result = await self.db.execute(select(Job))
        total = len(count_result.all())
        
        # Get paginated jobs
        offset = (page - 1) * page_size
        result = await self.db.execute(
            select(Job)
            .order_by(Job.created_at.desc())
            .offset(offset)
            .limit(page_size)
        )
        jobs = result.scalars().all()
        
        return list(jobs), total
    
    async def update_job_status(
        self,
        job_id: str,
        status: JobStatus,
        progress: Optional[int] = None,
        current_step: Optional[str] = None,
        error_message: Optional[str] = None
    ) -> None:
        """Update job status"""
        update_data = {"status": status}
        
        if progress is not None:
            update_data["progress"] = progress
        
        if current_step is not None:
            update_data["current_step"] = current_step
        
        if error_message is not None:
            update_data["error_message"] = error_message
        
        if status == JobStatus.COMPLETED:
            update_data["completed_at"] = datetime.utcnow()
            update_data["progress"] = 100
        
        await self.db.execute(
            update(Job)
            .where(Job.id == job_id)
            .values(**update_data)
        )
        await self.db.commit()
        
        logger.info(f"Updated job {job_id}: status={status}, progress={progress}")
    
    async def save_serp_data(self, job_id: str, serp_data: dict) -> None:
        """Save SERP analysis data to job"""
        await self.db.execute(
            update(Job)
            .where(Job.id == job_id)
            .values(serp_data=safe_json_dumps(serp_data))
        )
        await self.db.commit()
    
    async def save_outline(self, job_id: str, outline: dict) -> None:
        """Save article outline to job"""
        await self.db.execute(
            update(Job)
            .where(Job.id == job_id)
            .values(outline=safe_json_dumps(outline))
        )
        await self.db.commit()
    
    async def save_quality_score(self, job_id: str, quality_score: float) -> None:
        """Save quality score to job"""
        await self.db.execute(
            update(Job)
            .where(Job.id == job_id)
            .values(quality_score=quality_score)
        )
        await self.db.commit()
    
    async def save_article(self, job_id: str, article_data: dict) -> Article:
        """Save generated article"""
        article = Article(
            job_id=job_id,
            title=article_data['title'],
            meta_description=article_data['meta_description'],
            content=safe_json_dumps(article_data['content']),
            seo_metadata=safe_json_dumps(article_data['seo_metadata']),
            internal_links=safe_json_dumps(article_data['internal_links']),
            external_references=safe_json_dumps(article_data['external_references']),
            word_count=article_data['word_count']
        )
        
        self.db.add(article)
        await self.db.commit()
        await self.db.refresh(article)
        
        logger.info(f"Saved article for job {job_id}")
        return article
    
    async def get_article(self, job_id: str) -> Optional[Article]:
        """Get article by job ID"""
        result = await self.db.execute(
            select(Article).where(Article.job_id == job_id)
        )
        return result.scalar_one_or_none()
    
    async def delete_job(self, job_id: str) -> bool:
        """Delete job and associated article"""
        result = await self.db.execute(
            delete(Job).where(Job.id == job_id)
        )
        await self.db.commit()
        
        deleted = result.rowcount > 0
        if deleted:
            logger.info(f"Deleted job {job_id}")
        return deleted

