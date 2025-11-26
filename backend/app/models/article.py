from sqlalchemy import Column, String, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import BaseModel


class Article(BaseModel):
    __tablename__ = "articles"
    
    job_id = Column(String(36), ForeignKey("jobs.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    title = Column(String(500), nullable=False)
    meta_description = Column(Text, nullable=True)
    content = Column(Text, nullable=False)  # JSON stored as text
    seo_metadata = Column(Text, nullable=True)  # JSON stored as text
    internal_links = Column(Text, nullable=True)  # JSON stored as text
    external_references = Column(Text, nullable=True)  # JSON stored as text
    faq_section = Column(Text, nullable=True)  # JSON stored as text
    word_count = Column(Integer, nullable=False)
    
    # Relationship
    # job = relationship("Job", backref="article")

