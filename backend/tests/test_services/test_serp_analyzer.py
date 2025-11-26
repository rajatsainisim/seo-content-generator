import pytest
from app.services.serp_analyzer import SERPAnalyzer


@pytest.mark.asyncio
async def test_serp_analyzer_basic():
    """Test basic SERP analysis"""
    analyzer = SERPAnalyzer(use_mock=True)
    
    result = await analyzer.analyze("test topic")
    
    assert result is not None
    assert len(result.serp_results) == 10
    assert len(result.primary_keywords) > 0
    assert len(result.common_themes) > 0


@pytest.mark.asyncio
async def test_serp_analyzer_keyword_extraction():
    """Test keyword extraction from SERP"""
    analyzer = SERPAnalyzer(use_mock=True)
    
    result = await analyzer.analyze("productivity tools for remote teams")
    
    # Check that keywords are extracted
    assert "productivity" in result.primary_keywords or "tools" in result.primary_keywords
    assert len(result.secondary_keywords) > 0


@pytest.mark.asyncio
async def test_serp_analyzer_themes():
    """Test theme extraction"""
    analyzer = SERPAnalyzer(use_mock=True)
    
    result = await analyzer.analyze("best tools guide")
    
    # Should detect theme patterns
    assert len(result.common_themes) > 0

