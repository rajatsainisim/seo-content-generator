from pydantic import BaseModel


class SERPResult(BaseModel):
    rank: int
    url: str
    title: str
    snippet: str


class SERPAnalysis(BaseModel):
    primary_keywords: list[str]
    secondary_keywords: list[str]
    common_themes: list[str]
    serp_results: list[SERPResult]

