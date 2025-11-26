from app.schemas.serp import SERPResult
from typing import List


def generate_mock_serp_results(topic: str) -> List[SERPResult]:
    """Generate realistic mock SERP results for a given topic"""
    
    # Extract keywords from topic
    keywords = topic.lower().split()
    base_keyword = " ".join(keywords[:3]) if len(keywords) >= 3 else topic
    
    mock_results = [
        SERPResult(
            rank=1,
            url=f"https://example.com/{'-'.join(keywords[:2])}-guide",
            title=f"Complete Guide to {topic.title()} in 2024",
            snippet=f"Discover everything you need to know about {topic}. This comprehensive guide covers best practices, tips, and expert insights to help you succeed."
        ),
        SERPResult(
            rank=2,
            url=f"https://topsite.com/{'-'.join(keywords)}-tips",
            title=f"Top 10 {topic.title()} Tips for Beginners",
            snippet=f"Learn the essential tips and tricks for {base_keyword}. Our expert team has compiled the most effective strategies to get started quickly."
        ),
        SERPResult(
            rank=3,
            url=f"https://expertblog.com/ultimate-{'-'.join(keywords[:2])}",
            title=f"Ultimate {topic.title()} Resource: What You Need to Know",
            snippet=f"Everything about {topic} explained in simple terms. Includes real-world examples, case studies, and actionable advice."
        ),
        SERPResult(
            rank=4,
            url=f"https://techreview.com/{'-'.join(keywords)}-2024",
            title=f"Best {topic.title()} Solutions in 2024",
            snippet=f"We tested dozens of options for {base_keyword} and found the best solutions. Compare features, pricing, and user reviews."
        ),
        SERPResult(
            rank=5,
            url=f"https://industry-leader.com/{keywords[0]}-resources",
            title=f"How to Master {topic.title()}: Step-by-Step Guide",
            snippet=f"Master {topic} with our step-by-step tutorial. Suitable for all skill levels with detailed instructions and screenshots."
        ),
        SERPResult(
            rank=6,
            url=f"https://blogpost.com/{'-'.join(keywords)}-explained",
            title=f"{topic.title()} Explained: A Comprehensive Overview",
            snippet=f"Understanding {topic} doesn't have to be complicated. This guide breaks down complex concepts into easy-to-understand sections."
        ),
        SERPResult(
            rank=7,
            url=f"https://businesstools.com/best-{keywords[0]}-strategies",
            title=f"Proven {topic.title()} Strategies That Work",
            snippet=f"These {topic} strategies have been proven to deliver results. Learn from successful case studies and industry experts."
        ),
        SERPResult(
            rank=8,
            url=f"https://digitalguide.com/{'-'.join(keywords[:2])}-checklist",
            title=f"The Essential {topic.title()} Checklist",
            snippet=f"Don't miss any important steps with our comprehensive {topic} checklist. Perfect for both beginners and professionals."
        ),
        SERPResult(
            rank=9,
            url=f"https://tutorial-hub.com/learn-{'-'.join(keywords)}",
            title=f"Learn {topic.title()}: Free Tutorial and Resources",
            snippet=f"Free tutorials and resources to help you learn {topic}. Includes video guides, templates, and downloadable resources."
        ),
        SERPResult(
            rank=10,
            url=f"https://comparison-site.com/{keywords[0]}-comparison",
            title=f"{topic.title()} Comparison: Which is Right for You?",
            snippet=f"Compare different approaches to {topic}. Find the perfect solution that fits your needs and budget."
        ),
    ]
    
    return mock_results

