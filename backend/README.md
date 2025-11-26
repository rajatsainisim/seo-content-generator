# Backend - SEO Content Generator API

FastAPI-based backend service for AI-powered SEO content generation.

## 🚀 Quick Start

### Using Docker (Recommended)

```bash
# From project root
docker-compose up -d backend

# Run migrations
docker-compose exec backend alembic upgrade head

# View logs
docker-compose logs -f backend
```

### Local Development

```bash
cd backend

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="mysql+aiomysql://user:pass@localhost:3306/seo_platform"
export REDIS_URL="redis://localhost:6379/0"
export OPENAI_API_KEY="your-key-here"

# Run migrations
alembic upgrade head

# Start server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 📁 Project Structure

```
backend/
├── app/
│   ├── api/v1/
│   │   ├── endpoints/      # API route handlers
│   │   │   ├── health.py
│   │   │   ├── jobs.py
│   │   │   └── articles.py
│   │   └── router.py       # API router configuration
│   ├── core/
│   │   ├── config.py       # Settings and configuration
│   │   ├── database.py     # Database connection
│   │   └── logging.py      # Logging setup
│   ├── models/
│   │   ├── base.py         # Base model
│   │   ├── job.py          # Job model
│   │   └── article.py      # Article model
│   ├── schemas/
│   │   ├── job.py          # Job schemas (Pydantic)
│   │   ├── article.py      # Article schemas
│   │   ├── serp.py         # SERP schemas
│   │   └── response.py     # API response schemas
│   ├── services/
│   │   ├── serp_analyzer.py     # SERP analysis logic
│   │   ├── content_generator.py # AI content generation
│   │   ├── seo_validator.py     # SEO validation
│   │   ├── job_manager.py       # Job management
│   │   └── llm_client.py        # OpenAI API client
│   ├── tasks/
│   │   └── celery_tasks.py # Async job processing
│   ├── utils/
│   │   ├── mock_serp.py    # Mock SERP data
│   │   └── helpers.py      # Utility functions
│   └── main.py             # FastAPI application
├── alembic/                # Database migrations
├── tests/                  # Test suite
├── requirements.txt        # Python dependencies
└── Dockerfile
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file:

```env
# Database
DATABASE_URL=mysql+aiomysql://seo_user:password@mysql:3306/seo_platform

# Redis
REDIS_URL=redis://redis:6379/0

# OpenAI
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4-turbo-preview

# App Settings
APP_NAME=SEO Content Generator
DEBUG=True
LOG_LEVEL=INFO

# SERP
USE_MOCK_SERP=True
```

## 📊 Database Schema

### Jobs Table
```sql
- id (VARCHAR(36), PK)
- topic (VARCHAR(500))
- target_word_count (INT)
- language (VARCHAR(10))
- status (ENUM: pending, running, completed, failed)
- progress (INT)
- current_step (VARCHAR(100))
- serp_data (JSON/TEXT)
- outline (JSON/TEXT)
- quality_score (FLOAT)
- error_message (TEXT)
- created_at (DATETIME)
- updated_at (DATETIME)
- completed_at (DATETIME)
```

### Articles Table
```sql
- id (VARCHAR(36), PK)
- job_id (VARCHAR(36), FK → jobs.id)
- title (VARCHAR(500))
- meta_description (TEXT)
- content (JSON/TEXT)
- seo_metadata (JSON/TEXT)
- internal_links (JSON/TEXT)
- external_references (JSON/TEXT)
- word_count (INT)
- created_at (DATETIME)
- updated_at (DATETIME)
```

## 🛠️ API Endpoints

### Health Check
```
GET /api/v1/health
```

### Jobs
```
POST   /api/v1/jobs              # Create new job
GET    /api/v1/jobs              # List jobs (paginated)
GET    /api/v1/jobs/{id}         # Get job details
DELETE /api/v1/jobs/{id}         # Delete job
```

### Articles
```
GET  /api/v1/jobs/{id}/article   # Get generated article
POST /api/v1/jobs/{id}/validate  # Re-validate article
GET  /api/v1/jobs/{id}/export    # Export article
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_services/test_serp_analyzer.py

# Run with verbose output
pytest -v
```

## 🔄 Database Migrations

```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1

# Show current version
alembic current

# Show migration history
alembic history
```

## 📝 Adding New Features

### 1. Add New Endpoint

```python
# app/api/v1/endpoints/new_feature.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/new-endpoint")
async def new_endpoint():
    return {"message": "Hello"}
```

Register in `app/api/v1/router.py`:
```python
from app.api.v1.endpoints import new_feature

api_router.include_router(new_feature.router, tags=["new"])
```

### 2. Add New Service

```python
# app/services/new_service.py
class NewService:
    async def do_something(self):
        pass
```

### 3. Add Database Model

```python
# app/models/new_model.py
from app.models.base import BaseModel
from sqlalchemy import Column, String

class NewModel(BaseModel):
    __tablename__ = "new_table"
    name = Column(String(100))
```

Create migration:
```bash
alembic revision --autogenerate -m "add new_table"
alembic upgrade head
```

## 🚀 Production Deployment

### Using Docker

```bash
# Build image
docker build -t seo-backend .

# Run container
docker run -d \
  -p 8000:8000 \
  -e DATABASE_URL="..." \
  -e OPENAI_API_KEY="..." \
  --name seo-backend \
  seo-backend
```

### Environment Preparation

1. Set `DEBUG=False`
2. Use strong database passwords
3. Enable HTTPS
4. Set up proper logging
5. Configure monitoring
6. Set up backup strategy

## 📚 Key Dependencies

- **FastAPI** (0.109.0) - Web framework
- **SQLAlchemy** (2.0.25) - ORM
- **Alembic** (1.13.1) - Migrations
- **Pydantic** (2.5.3) - Data validation
- **aiomysql** (0.2.0) - Async MySQL driver
- **Celery** (5.3.6) - Task queue
- **Redis** (5.0.1) - Cache & broker
- **OpenAI** (1.7.2) - AI integration

## 🔍 Code Quality

```bash
# Format code
black app/

# Sort imports
isort app/

# Lint
flake8 app/

# Type checking
mypy app/
```

## 📖 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Celery Documentation](https://docs.celeryq.dev/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)

---

**Built with FastAPI & Python 3.11**

