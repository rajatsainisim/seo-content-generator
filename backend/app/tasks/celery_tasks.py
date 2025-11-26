from celery import Celery
from app.core.config import settings
from app.core.database import AsyncSessionLocal
from app.services.serp_analyzer import SERPAnalyzer
from app.services.content_generator import ContentGenerator
from app.services.seo_validator import SEOValidator
from app.services.job_manager import JobManager
from app.models.job import JobStatus
from app.schemas.serp import SERPAnalysis
import logging
import asyncio

logger = logging.getLogger(__name__)

# Initialize Celery
celery_app = Celery(
    "seo_generator",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND
)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)


def run_async(coro):
    """Helper to run async functions in Celery"""
    loop = asyncio.get_event_loop()
    return loop.run_until_complete(coro)


@celery_app.task(name="generate_article_task")
def generate_article_task(job_id: str):
    """Celery task to generate article asynchronously"""
    logger.info(f"Starting article generation for job {job_id}")
    
    try:
        # Run async job
        run_async(_generate_article_async(job_id))
        logger.info(f"Article generation completed for job {job_id}")
        return {"status": "success", "job_id": job_id}
    
    except Exception as e:
        logger.error(f"Error generating article for job {job_id}: {str(e)}")
        # Update job status to failed
        run_async(_mark_job_failed(job_id, str(e)))
        return {"status": "error", "job_id": job_id, "error": str(e)}


async def _generate_article_async(job_id: str):
    """Async function to generate article"""
    async with AsyncSessionLocal() as db:
        job_manager = JobManager(db)
        
        # Get job
        job = await job_manager.get_job(job_id)
        if not job:
            raise Exception(f"Job {job_id} not found")
        
        try:
            # Immediately start with RUNNING status (skip long PENDING state)
            await job_manager.update_job_status(
                job_id,
                JobStatus.RUNNING,
                progress=5,
                current_step="Initializing article generation"
            )
            
            await job_manager.update_job_status(
                job_id,
                JobStatus.RUNNING,
                progress=15,
                current_step="Analyzing SERP results"
            )
            
            # Step 1: SERP Analysis
            serp_analyzer = SERPAnalyzer(use_mock=settings.USE_MOCK_SERP)
            serp_analysis = await serp_analyzer.analyze(job.topic)
            await job_manager.save_serp_data(job_id, serp_analysis.model_dump())
            
            await job_manager.update_job_status(
                job_id,
                JobStatus.RUNNING,
                progress=30,
                current_step="Generating article outline"
            )
            
            # Step 2: Content Generation
            content_generator = ContentGenerator()
            
            await job_manager.update_job_status(
                job_id,
                JobStatus.RUNNING,
                progress=40,
                current_step="Generating article content"
            )
            
            article_data = await content_generator.generate_article(
                topic=job.topic,
                serp_analysis=serp_analysis,
                target_word_count=job.target_word_count,
                language=job.language
            )
            
            await job_manager.update_job_status(
                job_id,
                JobStatus.RUNNING,
                progress=75,
                current_step="Validating SEO quality"
            )
            
            # Step 3: SEO Validation
            seo_validator = SEOValidator()
            validation_result = seo_validator.validate_article(
                article_data,
                job.target_word_count
            )
            
            quality_score = validation_result['quality_score']
            await job_manager.save_quality_score(job_id, quality_score)
            
            await job_manager.update_job_status(
                job_id,
                JobStatus.RUNNING,
                progress=90,
                current_step="Saving article"
            )
            
            # Step 4: Save Article
            await job_manager.save_article(job_id, article_data)
            
            # Step 5: Mark as completed
            await job_manager.update_job_status(
                job_id,
                JobStatus.COMPLETED,
                progress=100,
                current_step="Completed"
            )
            
            logger.info(f"Successfully generated article for job {job_id} with quality score {quality_score}")
        
        except Exception as e:
            logger.error(f"Error in article generation: {str(e)}")
            await job_manager.update_job_status(
                job_id,
                JobStatus.FAILED,
                error_message=str(e)
            )
            raise


async def _mark_job_failed(job_id: str, error_message: str):
    """Mark job as failed"""
    async with AsyncSessionLocal() as db:
        job_manager = JobManager(db)
        await job_manager.update_job_status(
            job_id,
            JobStatus.FAILED,
            error_message=error_message
        )

