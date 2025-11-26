# SEO Content Generator - AI-Powered Article Generation Platform

A full-stack application that generates SEO-optimized articles using AI, complete with SERP analysis, content generation, and quality validation.

## 🚀 Features

- **🔍 SERP Analysis**: Analyzes top 10 search results to understand competitive landscape
- **📝 AI Content Generation**: GPT-4 powered article generation with proper heading structure (H1 → H2 → H3)
- **✅ SEO Validation**: Automated quality checks for SEO best practices with intelligent scoring
- **⚡ Fast Job Processing**: Lightning-fast transition from PENDING to RUNNING state (< 2 seconds)
- **🎯 Real-time Progress**: Live status updates with smooth animations every 2 seconds
- **📊 Quality Scoring**: Intelligent SEO quality score (40-95 range) with weighted criteria
- **🔗 Smart Linking**: Internal and external link suggestions with contextual placement
- **❓ FAQ Generation**: Automatic FAQ section based on common search queries
- **💾 MySQL Database**: Persistent storage with async SQLAlchemy and automatic migrations
- **🎨 Modern UI/UX**: Smooth progress animations, multi-tab sync, professional interface
- **🐳 Docker Support**: Complete containerized setup with zero manual configuration
- **🔄 Async Processing**: Celery-based job queue with Redis for scalable background processing

## 🏗️ Project Structure

```
seo-content-generator/
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── api/               # API endpoints
│   │   │   └── v1/
│   │   │       └── endpoints/ # Job & Article routes
│   │   ├── core/              # Configuration & database
│   │   ├── models/            # SQLAlchemy models
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── services/          # Business logic
│   │   │   ├── content_generator.py
│   │   │   ├── seo_validator.py
│   │   │   ├── serp_analyzer.py
│   │   │   └── llm_client.py
│   │   ├── tasks/             # Celery tasks
│   │   └── utils/             # Helper functions
│   ├── alembic/               # Database migrations
│   ├── tests/                 # Unit tests
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/                   # React Frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── article/       # Article viewer
│   │   │   ├── jobs/          # Job management
│   │   │   ├── layout/        # Layout components
│   │   │   └── ui/            # Shadcn UI components
│   │   ├── hooks/             # Custom React hooks
│   │   ├── pages/             # Route pages
│   │   ├── services/          # API client
│   │   └── types/             # TypeScript types
│   ├── Dockerfile
│   └── package.json
│
├── examples/                   # Real output examples
│   ├── example1_python_web_development.json
│   ├── example2_digital_marketing.json
│   ├── example3_keyword_research_tools.json
│   ├── example4_machine_learning_tools.json
│   ├── example5_seo_tools.json
│   └── README.md
│
├── docker-compose.yml          # Service orchestration
├── .env.example               # Environment template
├── .gitignore
├── README.md                  # Main documentation
└── SETUP_GUIDE.md             # Detailed setup instructions
```

### Tech Stack

**Frontend:**
- React 18 + TypeScript
- Vite (build tool)
- Shadcn/ui + TailwindCSS
- React Query (TanStack Query)
- React Router v6
- Axios

**Backend:**
- FastAPI (async Python web framework)
- SQLAlchemy 2.0 (async ORM)
- MySQL 8.0 (database)
- Redis (cache + Celery broker)
- Celery (async task queue)
- OpenAI GPT-4 (content generation)
- Alembic (database migrations)

**Infrastructure:**
- Docker & Docker Compose
- MySQL (persistent storage)
- Redis (task queue & caching)

## 📋 Prerequisites

- Docker & Docker Compose
- OpenAI API key
- 4GB+ RAM recommended

## 🚀 Quick Start

### 1. Clone Repository

```bash
git clone https://github.com/rajatsainisim/seo-content-generator.git
cd seo-content-generator
```

### 2. Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your OpenAI API key
nano .env
```

**Required Configuration:**
```env
OPENAI_API_KEY=sk-your-actual-openai-key-here
```

### 3. Start All Services

```bash
# Start all containers
docker-compose up -d

# View logs
docker-compose logs -f

# Check service status
docker-compose ps
```

### 4. Database Migrations (Automatic)

Database migrations run automatically when the backend starts! No manual intervention needed.

If you need to run migrations manually:
```bash
docker compose exec backend alembic upgrade head
```

### 5. Access Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📖 Usage

### Creating an Article

1. Navigate to http://localhost:3000
2. Click "New Job" or go to "Create Job" page
3. Fill in the form:
   - **Topic**: e.g., "best productivity tools for remote teams"
   - **Target Word Count**: 1000-5000 (default: 1500)
   - **Language**: 2-letter code (default: "en")
4. Click "Generate Article"
5. You'll be redirected to the job details page
6. Watch real-time progress updates
7. Once complete, view the generated article with:
   - Full article preview
   - SEO analysis
   - Keyword metrics
   - Link suggestions
   - FAQ section

### API Usage

#### Create Job
```bash
curl -X POST http://localhost:8000/api/v1/jobs \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "best productivity tools for remote teams",
    "target_word_count": 1500,
    "language": "en"
  }'
```

#### Get Job Status
```bash
curl http://localhost:8000/api/v1/jobs/{job_id}
```

#### Get Generated Article
```bash
curl http://localhost:8000/api/v1/jobs/{job_id}/article
```

## 🔧 Development

### Backend Development

```bash
# Enter backend container
docker-compose exec backend bash

# Run tests
pytest

# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

### Frontend Development

```bash
# Enter frontend container
docker-compose exec frontend sh

# Install new package
npm install package-name

# Build for production
npm run build
```

### Stop Services

```bash
# Stop all containers
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

## 📁 Project Structure

### Backend Structure
```
backend/
├── app/
│   ├── api/v1/endpoints/    # API route handlers
│   ├── core/                # Config, database, logging
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas
│   ├── services/            # Business logic
│   │   ├── serp_analyzer.py
│   │   ├── content_generator.py
│   │   ├── seo_validator.py
│   │   └── job_manager.py
│   ├── tasks/               # Celery tasks
│   ├── utils/               # Helper functions
│   └── main.py              # FastAPI app
├── alembic/                 # DB migrations
├── tests/                   # Test suite
├── requirements.txt
└── Dockerfile
```

### Frontend Structure
```
frontend/
├── src/
│   ├── components/
│   │   ├── ui/              # Shadcn components
│   │   ├── layout/          # Layout components
│   │   ├── jobs/            # Job-related components
│   │   └── article/         # Article viewer components
│   ├── pages/               # React Router pages
│   ├── hooks/               # Custom React hooks
│   ├── services/            # API client
│   ├── types/               # TypeScript types
│   └── lib/                 # Utilities
├── package.json
└── Dockerfile
```

## 🔍 How It Works

### Article Generation Flow

1. **User Submits Topic** → Frontend sends request to backend
2. **Job Created** → Job saved to MySQL with `pending` status
3. **Celery Task Triggered** → Background worker picks up job
4. **SERP Analysis** (Progress: 10-30%)
   - Fetches top 10 search results (mock or real API)
   - Extracts primary/secondary keywords
   - Identifies common themes
5. **Content Generation** (Progress: 30-75%)
   - Generates article outline
   - Creates introduction
   - Generates main sections (H2)
   - Generates subsections (H3)
   - Creates conclusion
   - Generates FAQ section
6. **SEO Validation** (Progress: 75-90%)
   - Validates heading hierarchy
   - Checks keyword density
   - Validates meta tags
   - Calculates quality score
7. **Save Article** (Progress: 90-100%)
   - Stores article in database
   - Updates job status to `completed`
8. **User Views Article** → Frontend displays results

## 🎯 Design Decisions

### 1. **Why Docker?**
- Easy setup across different environments
- Consistent development experience
- Production-ready deployment

### 2. **Why MySQL over SQLite?**
- Production-grade database
- Demonstrates enterprise-level architecture
- Supports concurrent connections
- Industry standard for scalable applications

### 3. **Why Celery?**
- Industry-standard async task queue
- Scalable (can add more workers)
- Reliable job processing
- Supports retries and error handling

### 4. **Why React over Svelte?**
- Most popular framework in enterprise
- Rich ecosystem (Shadcn/ui, React Query)
- Large community and extensive documentation
- Industry standard for scalable applications

### 5. **Why FastAPI?**
- Modern async Python framework
- Automatic API documentation
- Type hints & validation
- High performance
- Growing industry adoption

### 6. **Why Mock SERP Data?**
- Avoids API costs during development
- Faster testing
- Predictable results
- Easy to switch to real API

## 🧪 Testing

### Backend Tests
```bash
# Run all tests
docker-compose exec backend pytest

# Run with coverage
docker-compose exec backend pytest --cov=app

# Run specific test
docker-compose exec backend pytest tests/test_services/test_serp_analyzer.py
```

### Test Coverage
- SERP analyzer logic
- Content generation
- SEO validation rules
- API endpoints
- Job lifecycle

## 🔐 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MYSQL_DATABASE` | MySQL database name | seo_platform |
| `MYSQL_USER` | MySQL username | seo_user |
| `MYSQL_PASSWORD` | MySQL password | - |
| `DATABASE_URL` | Full database connection string | - |
| `REDIS_URL` | Redis connection string | redis://redis:6379/0 |
| `OPENAI_API_KEY` | OpenAI API key | - |
| `OPENAI_MODEL` | GPT model to use | gpt-4-turbo-preview |
| `USE_MOCK_SERP` | Use mock SERP data | True |
| `DEBUG` | Debug mode | True |

## 📊 API Endpoints

### Health
- `GET /api/v1/health` - Health check

### Jobs
- `POST /api/v1/jobs` - Create new job
- `GET /api/v1/jobs` - List all jobs (paginated)
- `GET /api/v1/jobs/{job_id}` - Get job details
- `DELETE /api/v1/jobs/{job_id}` - Delete job

### Articles
- `GET /api/v1/jobs/{job_id}/article` - Get generated article
- `POST /api/v1/jobs/{job_id}/validate` - Re-validate article
- `GET /api/v1/jobs/{job_id}/export` - Export article (JSON/Markdown)

## 🚨 Troubleshooting

### MySQL Connection Error
```bash
# Check if MySQL is running
docker-compose ps

# Check MySQL logs
docker-compose logs mysql

# Recreate MySQL container
docker-compose down
docker-compose up -d mysql
```

### Celery Worker Not Processing Jobs
```bash
# Check Celery logs
docker-compose logs celery-worker

# Restart Celery worker
docker-compose restart celery-worker

# Check Redis connection
docker-compose exec backend python -c "import redis; r = redis.from_url('redis://redis:6379/0'); print(r.ping())"
```

### Frontend Not Loading
```bash
# Check frontend logs
docker-compose logs frontend

# Rebuild frontend
docker-compose up -d --build frontend
```

### OpenAI API Error
- Verify your API key in `.env`
- Check API usage limits
- Ensure sufficient credits

## 🎯 Technical Highlights

This project demonstrates:

✅ **Full-stack development** (React + FastAPI)  
✅ **Database design** (MySQL, async SQLAlchemy)  
✅ **Async processing** (Celery, Redis)  
✅ **API design** (RESTful, OpenAPI/Swagger)  
✅ **Docker proficiency** (docker-compose, multi-container)  
✅ **Modern frontend** (TypeScript, React Query, Tailwind)  
✅ **Testing** (pytest, test coverage)  
✅ **AI integration** (OpenAI GPT-4)  
✅ **Code organization** (clean architecture, separation of concerns)  
✅ **Production readiness** (logging, error handling, validation)

## 📝 License

This project is created for educational and demonstration purposes.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 📧 Contact

For questions or issues, please open an issue in the repository.

---

**Built with ❤️ using modern technologies and best practices**

