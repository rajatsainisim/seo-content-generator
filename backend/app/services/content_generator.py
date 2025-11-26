from app.services.llm_client import LLMClient
from app.schemas.serp import SERPAnalysis
from app.schemas.article import (
    ArticleContent, ArticleSection, H3Subsection, FAQItem,
    InternalLink, ExternalReference, SEOMetadata
)
from app.utils.helpers import count_words, extract_keywords
from typing import Dict, Any, List
import logging
import json

logger = logging.getLogger(__name__)


class ContentGenerator:
    """Generates SEO-optimized article content using AI"""
    
    def __init__(self):
        self.llm = LLMClient()
    
    async def generate_article(
        self,
        topic: str,
        serp_analysis: SERPAnalysis,
        target_word_count: int = 1500,
        language: str = "en"
    ) -> Dict[str, Any]:
        """Generate complete article with all SEO components"""
        logger.info(f"Generating article for topic: {topic}")
        
        # Step 1: Generate outline
        outline = await self._generate_outline(topic, serp_analysis)
        
        # Step 2: Generate content sections
        content = await self._generate_content_sections(topic, outline, serp_analysis, target_word_count)
        
        # Step 3: Generate meta tags
        title, meta_description = await self._generate_meta_tags(topic, serp_analysis)
        
        # Step 4: Generate FAQ
        faq = await self._generate_faq(topic, serp_analysis)
        content['faq'] = faq
        
        # Step 5: Generate linking suggestions
        internal_links = self._generate_internal_links(topic, content)
        external_references = self._generate_external_references(topic, serp_analysis)
        
        # Step 6: Calculate SEO metadata
        full_text = self._extract_full_text(content)
        seo_metadata = self._calculate_seo_metadata(full_text, serp_analysis)
        
        article_data = {
            "title": title,
            "meta_description": meta_description,
            "content": content,
            "seo_metadata": seo_metadata,
            "internal_links": internal_links,
            "external_references": external_references,
            "word_count": count_words(full_text)
        }
        
        logger.info(f"Article generated: {article_data['word_count']} words")
        return article_data
    
    async def _generate_outline(self, topic: str, serp_analysis: SERPAnalysis) -> Dict[str, Any]:
        """Generate article outline based on SERP analysis"""
        themes = ", ".join(serp_analysis.common_themes[:4])
        keywords = ", ".join(serp_analysis.primary_keywords[:5])
        
        prompt = f"""Create a detailed article outline for: "{topic}"

Based on SERP analysis:
- Common themes: {themes}
- Primary keywords: {keywords}

Generate an outline with:
1. H1 (main heading)
2. 4-6 H2 sections (main topics)
3. 2-3 H3 subsections for each H2

Return as JSON format:
{{
  "h1": "Main title",
  "sections": [
    {{
      "h2": "Section title",
      "h3_subsections": ["Subsection 1", "Subsection 2"]
    }}
  ]
}}"""
        
        response = await self.llm.generate_completion(prompt, temperature=0.7, max_tokens=1000)
        
        try:
            # Extract JSON from response
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            if json_start != -1 and json_end > json_start:
                outline = json.loads(response[json_start:json_end])
            else:
                outline = json.loads(response)
            return outline
        except:
            # Fallback outline
            return {
                "h1": topic.title(),
                "sections": [
                    {"h2": "Introduction", "h3_subsections": []},
                    {"h2": "Key Concepts", "h3_subsections": ["Understanding Basics", "Core Principles"]},
                    {"h2": "Best Practices", "h3_subsections": ["Tips and Strategies", "Common Mistakes"]},
                    {"h2": "Implementation Guide", "h3_subsections": ["Step-by-Step Process", "Tools and Resources"]},
                    {"h2": "Conclusion", "h3_subsections": []}
                ]
            }
    
    async def _generate_content_sections(
        self,
        topic: str,
        outline: Dict[str, Any],
        serp_analysis: SERPAnalysis,
        target_word_count: int
    ) -> Dict[str, Any]:
        """Generate content for each section"""
        keywords_str = ", ".join(serp_analysis.primary_keywords[:5])
        words_per_section = target_word_count // (len(outline['sections']) + 1)
        
        # Generate introduction
        intro_prompt = f"""Write an engaging introduction (150-200 words) for an article about: "{topic}"

Keywords to naturally include: {keywords_str}

The introduction should:
- Hook the reader
- Explain what the article covers
- Include the primary keyword naturally
"""
        introduction = await self.llm.generate_completion(intro_prompt, max_tokens=500)
        
        # Generate sections
        sections = []
        for section_outline in outline['sections']:
            h2 = section_outline['h2']
            
            section_prompt = f"""Write content ({words_per_section} words) for the section: "{h2}"

Article topic: {topic}
Keywords: {keywords_str}

Requirements:
- Informative and engaging
- Include relevant keywords naturally
- Professional tone
- Actionable insights
"""
            section_content = await self.llm.generate_completion(section_prompt, max_tokens=1000)
            
            # Generate H3 subsections if any
            h3_subsections = []
            for h3_title in section_outline.get('h3_subsections', [])[:2]:
                h3_prompt = f"""Write a brief paragraph (80-120 words) for: "{h3_title}"

Context: This is a subsection under "{h2}" in an article about {topic}.
"""
                h3_content = await self.llm.generate_completion(h3_prompt, max_tokens=300)
                h3_subsections.append({"h3": h3_title, "content": h3_content.strip()})
            
            sections.append({
                "h2": h2,
                "content": section_content.strip(),
                "h3_subsections": h3_subsections
            })
        
        # Generate conclusion
        conclusion_prompt = f"""Write a compelling conclusion (100-150 words) for an article about: "{topic}"

Summarize key takeaways and provide a call-to-action.
"""
        conclusion = await self.llm.generate_completion(conclusion_prompt, max_tokens=400)
        
        return {
            "h1": outline['h1'],
            "introduction": introduction.strip(),
            "sections": sections,
            "conclusion": conclusion.strip()
        }
    
    async def _generate_meta_tags(self, topic: str, serp_analysis: SERPAnalysis) -> tuple[str, str]:
        """Generate SEO title and meta description"""
        keywords = ", ".join(serp_analysis.primary_keywords[:3])
        
        prompt = f"""Generate SEO meta tags for an article about: "{topic}"

Keywords: {keywords}

Return as JSON:
{{
  "title": "SEO-optimized title (50-60 characters)",
  "meta_description": "Compelling meta description (150-160 characters)"
}}"""
        
        response = await self.llm.generate_completion(prompt, max_tokens=300)
        
        try:
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            if json_start != -1 and json_end > json_start:
                meta = json.loads(response[json_start:json_end])
            else:
                meta = json.loads(response)
            return meta['title'], meta['meta_description']
        except:
            return (
                f"{topic.title()} - Complete Guide",
                f"Discover everything you need to know about {topic}. Expert insights, best practices, and actionable tips."
            )
    
    async def _generate_faq(self, topic: str, serp_analysis: SERPAnalysis) -> List[Dict[str, str]]:
        """Generate FAQ section"""
        prompt = f"""Generate 4-5 frequently asked questions about: "{topic}"

Return as JSON array:
[
  {{"question": "...", "answer": "..."}},
  ...
]"""
        
        response = await self.llm.generate_completion(prompt, max_tokens=800)
        
        try:
            json_start = response.find('[')
            json_end = response.rfind(']') + 1
            if json_start != -1 and json_end > json_start:
                faq = json.loads(response[json_start:json_end])
            else:
                faq = json.loads(response)
            return faq[:5]
        except:
            return []
    
    def _generate_internal_links(self, topic: str, content: Dict[str, Any]) -> List[Dict[str, str]]:
        """Generate internal linking suggestions"""
        keywords = topic.lower().split()
        
        suggestions = [
            {
                "anchor_text": f"{' '.join(keywords[:2])} guide",
                "target_page": f"/{'-'.join(keywords[:2])}-comprehensive-guide",
                "context": "Link from introduction to comprehensive guide"
            },
            {
                "anchor_text": f"best {keywords[0]} practices",
                "target_page": f"/best-{keywords[0]}-practices",
                "context": "Link from best practices section"
            },
            {
                "anchor_text": f"{keywords[0]} tools",
                "target_page": f"/{keywords[0]}-tools-comparison",
                "context": "Link from tools/resources section"
            }
        ]
        
        return suggestions[:3]
    
    def _generate_external_references(self, topic: str, serp_analysis: SERPAnalysis) -> List[Dict[str, str]]:
        """Generate external reference suggestions"""
        # Use top SERP results as authoritative sources
        references = []
        
        for result in serp_analysis.serp_results[:3]:
            references.append({
                "source": result.title,
                "url": result.url,
                "context": f"Cite in relevant section discussing {topic}"
            })
        
        return references
    
    def _extract_full_text(self, content: Dict[str, Any]) -> str:
        """Extract all text content from article"""
        text_parts = [content['introduction']]
        
        for section in content['sections']:
            text_parts.append(section['content'])
            for subsection in section.get('h3_subsections', []):
                text_parts.append(subsection['content'])
        
        if content.get('conclusion'):
            text_parts.append(content['conclusion'])
        
        return " ".join(text_parts)
    
    def _calculate_seo_metadata(self, full_text: str, serp_analysis: SERPAnalysis) -> Dict[str, Any]:
        """Calculate SEO metadata"""
        word_count = count_words(full_text)
        
        # Extract keywords from content
        content_keywords = extract_keywords(full_text, max_keywords=15)
        
        # Calculate keyword density for primary keyword
        primary_keyword = serp_analysis.primary_keywords[0] if serp_analysis.primary_keywords else ""
        keyword_density = (full_text.lower().count(primary_keyword.lower()) / word_count * 100) if word_count > 0 else 0
        
        return {
            "primary_keywords": serp_analysis.primary_keywords[:5],
            "secondary_keywords": content_keywords[:10],
            "keyword_density": round(keyword_density, 2),
            "word_count": word_count
        }

