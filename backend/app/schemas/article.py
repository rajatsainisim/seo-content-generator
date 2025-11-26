from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class H3Subsection(BaseModel):
    h3: str
    content: str


class ArticleSection(BaseModel):
    h2: str
    content: str
    h3_subsections: Optional[list[H3Subsection]] = []


class FAQItem(BaseModel):
    question: str
    answer: str


class ArticleContent(BaseModel):
    h1: str
    introduction: str
    sections: list[ArticleSection]
    conclusion: Optional[str] = None
    faq: Optional[list[FAQItem]] = []


class InternalLink(BaseModel):
    anchor_text: str
    target_page: str
    context: Optional[str] = None


class ExternalReference(BaseModel):
    source: str
    url: str
    context: str


class SEOMetadata(BaseModel):
    primary_keywords: list[str]
    secondary_keywords: list[str]
    keyword_density: float
    word_count: int


class ArticleResponse(BaseModel):
    id: str
    job_id: str
    title: str
    meta_description: str
    content: ArticleContent
    seo_metadata: SEOMetadata
    internal_links: list[InternalLink]
    external_references: list[ExternalReference]
    word_count: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

