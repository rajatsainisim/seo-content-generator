import pytest
from app.services.seo_validator import SEOValidator


def test_seo_validator_word_count():
    """Test word count validation"""
    validator = SEOValidator()
    
    article_data = {
        "word_count": 1500,
        "title": "Test Title That Is Between Fifty And Seventy Characters Long",
        "meta_description": "This is a meta description that is exactly one hundred and fifty characters long to test the optimal range for SEO purposes in validation.",
        "content": {
            "h1": "Main Heading",
            "sections": [
                {"h2": "Section 1", "h3_subsections": []},
                {"h2": "Section 2", "h3_subsections": []},
                {"h2": "Section 3", "h3_subsections": []},
                {"h2": "Section 4", "h3_subsections": []}
            ]
        },
        "seo_metadata": {
            "keyword_density": 1.5
        },
        "internal_links": [{"anchor_text": "link1"}, {"anchor_text": "link2"}, {"anchor_text": "link3"}],
        "external_references": [{"url": "http://example.com"}, {"url": "http://example2.com"}]
    }
    
    result = validator.validate_article(article_data, target_word_count=1500)
    
    assert result["quality_score"] > 0
    assert "passed_checks" in result
    assert "issues" in result


def test_seo_validator_heading_hierarchy():
    """Test heading hierarchy validation"""
    validator = SEOValidator()
    
    # Valid hierarchy
    content = {
        "h1": "Main Title",
        "sections": [
            {
                "h2": "Section 1",
                "h3_subsections": [{"h3": "Subsection 1.1"}]
            }
        ]
    }
    
    assert validator._validate_heading_hierarchy(content) is True
    
    # Invalid - missing H1
    content_invalid = {
        "sections": [{"h2": "Section 1"}]
    }
    
    assert validator._validate_heading_hierarchy(content_invalid) is False


def test_seo_validator_quality_score():
    """Test quality score calculation"""
    validator = SEOValidator()
    
    score = validator._calculate_quality_score(passed=8, failed=2)
    assert score == 80.0
    
    score = validator._calculate_quality_score(passed=10, failed=0)
    assert score == 100.0
    
    score = validator._calculate_quality_score(passed=0, failed=10)
    assert score == 0.0

