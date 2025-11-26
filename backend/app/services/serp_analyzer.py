from app.schemas.serp import SERPResult, SERPAnalysis
from app.utils.mock_serp import generate_mock_serp_results
from app.utils.helpers import extract_keywords
from typing import List
from collections import Counter
import logging

logger = logging.getLogger(__name__)


class SERPAnalyzer:
    """Analyzes SERP (Search Engine Results Pages) to extract insights"""
    
    def __init__(self, use_mock: bool = True):
        self.use_mock = use_mock
    
    async def analyze(self, topic: str) -> SERPAnalysis:
        """Analyze SERP results for a given topic"""
        logger.info(f"Analyzing SERP for topic: {topic}")
        
        # Get SERP results (mock or real)
        serp_results = await self._fetch_serp_results(topic)
        
        # Extract insights
        primary_keywords = self._extract_primary_keywords(topic, serp_results)
        secondary_keywords = self._extract_secondary_keywords(serp_results)
        common_themes = self._extract_common_themes(serp_results)
        
        analysis = SERPAnalysis(
            primary_keywords=primary_keywords,
            secondary_keywords=secondary_keywords,
            common_themes=common_themes,
            serp_results=serp_results
        )
        
        logger.info(f"SERP analysis complete: {len(primary_keywords)} primary keywords, {len(common_themes)} themes")
        return analysis
    
    async def _fetch_serp_results(self, topic: str) -> List[SERPResult]:
        """Fetch SERP results (mock or from real API)"""
        if self.use_mock:
            return generate_mock_serp_results(topic)
        else:
            # TODO: Integrate with real SERP API (SerpAPI, DataForSEO, etc.)
            raise NotImplementedError("Real SERP API not implemented yet")
    
    def _extract_primary_keywords(self, topic: str, results: List[SERPResult]) -> List[str]:
        """Extract primary keywords from topic and SERP results"""
        # Start with topic words
        keywords = set(topic.lower().split())
        
        # Add keywords that appear in multiple titles
        title_words = []
        for result in results:
            title_words.extend(result.title.lower().split())
        
        word_counts = Counter(title_words)
        # Add words that appear in at least 3 titles
        for word, count in word_counts.items():
            if count >= 3 and len(word) > 3:
                keywords.add(word)
        
        # Return top keywords
        return list(keywords)[:5]
    
    def _extract_secondary_keywords(self, results: List[SERPResult]) -> List[str]:
        """Extract secondary keywords from snippets"""
        all_text = " ".join([r.snippet for r in results])
        keywords = extract_keywords(all_text, max_keywords=8)
        return keywords[:8]
    
    def _extract_common_themes(self, results: List[SERPResult]) -> List[str]:
        """Extract common themes from SERP results"""
        themes = []
        
        # Common patterns in titles
        all_titles = " ".join([r.title.lower() for r in results])
        
        # Look for common patterns
        theme_patterns = {
            'guide': ['guide', 'tutorial', 'how to', 'step-by-step'],
            'comparison': ['compare', 'comparison', 'vs', 'best'],
            'tips': ['tips', 'tricks', 'strategies', 'tactics'],
            'review': ['review', 'analysis', 'evaluation'],
            'list': ['top', 'best', 'list'],
            'beginner': ['beginner', 'start', 'intro', 'basics'],
            'advanced': ['advanced', 'expert', 'master', 'pro'],
            'tools': ['tools', 'software', 'apps', 'solutions'],
        }
        
        for theme, patterns in theme_patterns.items():
            if any(pattern in all_titles for pattern in patterns):
                themes.append(theme.replace('_', ' ').title())
        
        return themes[:6]

