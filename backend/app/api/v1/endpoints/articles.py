from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.article import ArticleResponse
from app.services.job_manager import JobManager
from app.utils.helpers import safe_json_loads
from app.models.job import JobStatus

router = APIRouter()


@router.get("/jobs/{job_id}/article", response_model=ArticleResponse)
async def get_article(
    job_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get generated article by job ID"""
    job_manager = JobManager(db)
    
    # Check if job exists and is completed
    job = await job_manager.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    if job.status != 'COMPLETED':
        raise HTTPException(
            status_code=400,
            detail=f"Article not ready. Job status: {job.status}"
        )
    
    # Get article
    article = await job_manager.get_article(job_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Parse JSON fields
    return ArticleResponse(
        id=article.id,
        job_id=article.job_id,
        title=article.title,
        meta_description=article.meta_description,
        content=safe_json_loads(article.content),
        seo_metadata=safe_json_loads(article.seo_metadata),
        internal_links=safe_json_loads(article.internal_links) or [],
        external_references=safe_json_loads(article.external_references) or [],
        word_count=article.word_count,
        created_at=article.created_at,
        updated_at=article.updated_at
    )


@router.post("/jobs/{job_id}/validate")
async def validate_article(
    job_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Re-validate article SEO quality"""
    from app.services.seo_validator import SEOValidator
    
    job_manager = JobManager(db)
    
    # Get job and article
    job = await job_manager.get_job(job_id)
    if not job or job.status != 'COMPLETED':
        raise HTTPException(status_code=400, detail="Job not completed")
    
    article = await job_manager.get_article(job_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Prepare article data
    article_data = {
        "title": article.title,
        "meta_description": article.meta_description,
        "content": safe_json_loads(article.content),
        "seo_metadata": safe_json_loads(article.seo_metadata),
        "internal_links": safe_json_loads(article.internal_links),
        "external_references": safe_json_loads(article.external_references),
        "word_count": article.word_count
    }
    
    # Validate
    validator = SEOValidator()
    validation_result = validator.validate_article(article_data, job.target_word_count)
    
    # Update quality score
    await job_manager.save_quality_score(job_id, validation_result['quality_score'])
    
    return validation_result


@router.get("/jobs/{job_id}/export")
async def export_article(
    job_id: str,
    format: str = "json",
    db: AsyncSession = Depends(get_db)
):
    """Export article in different formats"""
    job_manager = JobManager(db)
    
    job = await job_manager.get_job(job_id)
    if not job or job.status != 'COMPLETED':
        raise HTTPException(status_code=400, detail="Job not completed")
    
    article = await job_manager.get_article(job_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    if format == "json":
        return {
            "id": article.id,
            "job_id": article.job_id,
            "title": article.title,
            "meta_description": article.meta_description,
            "content": safe_json_loads(article.content),
            "seo_metadata": safe_json_loads(article.seo_metadata),
            "internal_links": safe_json_loads(article.internal_links),
            "external_references": safe_json_loads(article.external_references),
            "word_count": article.word_count
        }
    else:
        raise HTTPException(status_code=400, detail="Format not supported")

