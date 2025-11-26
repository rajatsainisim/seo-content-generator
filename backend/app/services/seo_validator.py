from typing import Dict, List, Any
from app.utils.helpers import count_words
import re
import logging

logger = logging.getLogger(__name__)


class SEOValidator:
    """Validates article content against SEO best practices"""
    
    def __init__(self):
        self.min_word_count = 500
        self.max_word_count = 5000
        self.optimal_keyword_density = (1.0, 2.5)  # 1-2.5%
    
    def validate_article(self, article_data: Dict[str, Any], target_word_count: int) -> Dict[str, Any]:
        """Validate article and calculate quality score"""
        logger.info("Validating article SEO quality")
        
        issues = []
        checks = []
        
        # 1. Word count check
        word_count = article_data.get('word_count', 0)
        word_count_diff = abs(word_count - target_word_count)
        word_count_variance = (word_count_diff / target_word_count) * 100 if target_word_count > 0 else 0
        
        if word_count < self.min_word_count:
            issues.append(f"Word count too low: {word_count} (minimum: {self.min_word_count})")
        elif word_count > self.max_word_count:
            issues.append(f"Word count too high: {word_count} (maximum: {self.max_word_count})")
        elif word_count_variance > 15:
            issues.append(f"Word count variance: {word_count_variance:.1f}% from target")
        else:
            checks.append("✓ Word count within acceptable range")
        
        # 2. Heading hierarchy check
        content = article_data.get('content', {})
        if self._validate_heading_hierarchy(content):
            checks.append("✓ Proper heading hierarchy (H1 > H2 > H3)")
        else:
            issues.append("Heading hierarchy not properly structured")
        
        # 3. Keyword density check
        seo_metadata = article_data.get('seo_metadata', {})
        keyword_density = seo_metadata.get('keyword_density', 0)
        
        if keyword_density < self.optimal_keyword_density[0]:
            issues.append(f"Keyword density too low: {keyword_density}% (recommended: 1-2.5%)")
        elif keyword_density > self.optimal_keyword_density[1]:
            issues.append(f"Keyword density too high: {keyword_density}% (recommended: 1-2.5%)")
        else:
            checks.append(f"✓ Optimal keyword density: {keyword_density}%")
        
        # 4. Title and meta description check
        title = article_data.get('title', '')
        meta_desc = article_data.get('meta_description', '')
        
        if 50 <= len(title) <= 70:
            checks.append("✓ Title length optimal (50-70 chars)")
        else:
            issues.append(f"Title length suboptimal: {len(title)} chars (recommended: 50-70)")
        
        if 150 <= len(meta_desc) <= 160:
            checks.append("✓ Meta description length optimal (150-160 chars)")
        else:
            issues.append(f"Meta description length suboptimal: {len(meta_desc)} chars (recommended: 150-160)")
        
        # 5. Content structure check
        sections = content.get('sections', [])
        if len(sections) >= 4:
            checks.append(f"✓ Good content structure: {len(sections)} sections")
        else:
            issues.append(f"Limited content structure: only {len(sections)} sections")
        
        # 6. Internal and external links check
        internal_links = article_data.get('internal_links', [])
        external_references = article_data.get('external_references', [])
        
        if len(internal_links) >= 3:
            checks.append(f"✓ Sufficient internal links: {len(internal_links)}")
        else:
            issues.append(f"Need more internal links: {len(internal_links)} (recommended: 3-5)")
        
        if len(external_references) >= 2:
            checks.append(f"✓ Sufficient external references: {len(external_references)}")
        else:
            issues.append(f"Need more external references: {len(external_references)} (recommended: 2-4)")
        
        # 7. FAQ section check
        faq = content.get('faq', [])
        if faq and len(faq) >= 3:
            checks.append(f"✓ FAQ section present: {len(faq)} questions")
        
        # Calculate quality score
        quality_score = self._calculate_quality_score(len(checks), len(issues))
        
        validation_result = {
            "quality_score": quality_score,
            "passed_checks": checks,
            "issues": issues,
            "total_checks": len(checks) + len(issues)
        }
        
        logger.info(f"Validation complete: Score {quality_score}/100, {len(issues)} issues found")
        return validation_result
    
    def _validate_heading_hierarchy(self, content: Dict[str, Any]) -> bool:
        """Validate that heading hierarchy is proper"""
        # Check H1 exists
        if not content.get('h1'):
            return False
        
        # Check H2 sections exist
        sections = content.get('sections', [])
        if not sections:
            return False
        
        # All sections should have H2
        for section in sections:
            if not section.get('h2'):
                return False
            
            # If H3 exists, it should be under H2
            h3_subsections = section.get('h3_subsections', [])
            for subsection in h3_subsections:
                if not subsection.get('h3'):
                    return False
        
        return True
    
    def _calculate_quality_score(self, passed: int, failed: int) -> float:
        """Calculate overall quality score with weighted criteria"""
        total = passed + failed
        if total == 0:
            return 50.0
        
        # Base score from passed/failed ratio
        base_score = (passed / total) * 100
        
        # Apply bonus/penalty modifiers for better differentiation
        # More passed checks = exponential bonus
        if passed >= 8:
            base_score = min(base_score + 10, 100)  # Excellent - bonus
        elif passed >= 6:
            base_score = min(base_score + 5, 95)    # Good - small bonus
        elif passed <= 3:
            base_score = max(base_score - 10, 30)   # Poor - penalty
        
        # Ensure score is within realistic range (40-95)
        score = max(40, min(95, base_score))
        
        return round(score, 1)

