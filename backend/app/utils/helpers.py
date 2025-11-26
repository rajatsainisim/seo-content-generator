import json
import re
from typing import List, Dict, Any
from collections import Counter


def extract_keywords(text: str, max_keywords: int = 10) -> List[str]:
    """Extract keywords from text using simple frequency analysis"""
    # Remove special characters and convert to lowercase
    text = re.sub(r'[^\w\s]', '', text.lower())
    
    # Split into words and filter short words
    words = [w for w in text.split() if len(w) > 3]
    
    # Common stop words to exclude
    stop_words = {
        'this', 'that', 'with', 'from', 'have', 'been', 'were', 'their',
        'about', 'would', 'there', 'which', 'when', 'where', 'will', 'your',
        'what', 'more', 'than', 'them', 'these', 'some', 'could', 'other'
    }
    
    words = [w for w in words if w not in stop_words]
    
    # Count word frequency
    word_counts = Counter(words)
    
    # Return most common words
    return [word for word, _ in word_counts.most_common(max_keywords)]


def calculate_keyword_density(content: str, keyword: str) -> float:
    """Calculate keyword density in content"""
    content_lower = content.lower()
    keyword_lower = keyword.lower()
    
    # Count total words
    total_words = len(re.findall(r'\w+', content_lower))
    
    if total_words == 0:
        return 0.0
    
    # Count keyword occurrences
    keyword_count = content_lower.count(keyword_lower)
    
    # Calculate density
    density = (keyword_count / total_words) * 100
    return round(density, 2)


def count_words(text: str) -> int:
    """Count words in text"""
    return len(re.findall(r'\w+', text))


def safe_json_dumps(data: Any) -> str:
    """Safely serialize data to JSON string"""
    try:
        return json.dumps(data)
    except Exception:
        return json.dumps(str(data))


def safe_json_loads(data: str) -> Any:
    """Safely deserialize JSON string"""
    try:
        return json.loads(data) if data else None
    except Exception:
        return None

