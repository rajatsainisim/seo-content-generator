# 🚀 Complete Setup Guide

This guide will help you set up and run the SEO Content Generator project from scratch.

## 📋 Prerequisites

Before starting, ensure you have:

- ✅ **Docker** (version 20.10+)
- ✅ **Docker Compose** (version 2.0+)
- ✅ **OpenAI API Key** ([Get one here](https://platform.openai.com/api-keys))
- ✅ **4GB+ RAM** available
- ✅ **Git** (to clone the repository)

### Verify Prerequisites

```bash
# Check Docker
docker --version
# Should show: Docker version 20.10.x or higher

# Check Docker Compose
docker-compose --version
# Should show: Docker Compose version 2.x.x or higher

# Check available RAM
free -h  # Linux
# OR
docker stats --no-stream  # Cross-platform
```

## 🎯 Step-by-Step Setup

### Step 1: Navigate to Project

```bash
cd /home/rajat/Music/seo-task
```

### Step 2: Configure Environment

```bash
# The .env file should already exist
# Edit it to add your OpenAI API key

nano .env
# OR
vim .env
# OR use any text editor
```

**Update this line in .env:**
```env
OPENAI_API_KEY=sk-proj-test-key-replace-with-real-key
```

Replace `sk-proj-test-key-replace-with-real-key` with your actual OpenAI API key.

**Important Environment Variables:**
```env
# MySQL (already configured)
MYSQL_DATABASE=seo_platform
MYSQL_USER=seo_user
MYSQL_PASSWORD=seo_password_change_me

# OpenAI (MUST UPDATE)
OPENAI_API_KEY=sk-your-actual-key-here

# Optional: Change these if needed
USE_MOCK_SERP=True
DEBUG=True
```

### Step 3: Start All Services

```bash
# Start all containers in detached mode
docker-compose up -d

# This will:
# 1. Pull required Docker images
# 2. Build custom images for backend and frontend
# 3. Start MySQL, Redis, Backend, Celery Worker, and Frontend
```

**Expected Output:**
```
Creating network "seo-task_seo-network" ... done
Creating volume "seo-task_mysql_data" ... done
Creating seo-mysql ... done
Creating seo-redis ... done
Creating seo-backend ... done
Creating seo-celery-worker ... done
Creating seo-frontend ... done
```

### Step 4: Verify Services are Running

```bash
# Check service status
docker-compose ps
```

**Expected Output:**
```
NAME                  STATUS              PORTS
seo-backend          Up 30 seconds       0.0.0.0:8000->8000/tcp
seo-celery-worker    Up 30 seconds       
seo-frontend         Up 30 seconds       0.0.0.0:3000->3000/tcp
seo-mysql            Up 30 seconds       0.0.0.0:3306->3306/tcp
seo-redis            Up 30 seconds       0.0.0.0:6379->6379/tcp
```

All services should show **"Up"** status.

### Step 5: Check Logs

```bash
# View logs from all services
docker-compose logs -f

# Or view specific service logs
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f celery-worker
```

**Press `Ctrl+C` to exit logs view**

### Step 6: Run Database Migrations

```bash
# Run Alembic migrations to create database tables
docker-compose exec backend alembic upgrade head
```

**Expected Output:**
```
INFO  [alembic.runtime.migration] Running upgrade  -> 001, Initial schema
```

### Step 7: Verify Installation

#### Check Backend API
```bash
curl http://localhost:8000/api/v1/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "app_name": "SEO Content Generator",
  "version": "1.0.0"
}
```

#### Check Frontend
Open browser and navigate to: http://localhost:3000

You should see the SEO Content Generator dashboard.

## 🎉 You're Ready!

### Access Points

- **Frontend UI**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📝 Quick Test

### Create Your First Article

1. **Via Frontend (Recommended)**
   - Go to http://localhost:3000
   - Click "New Job" or navigate to "Create Job"
   - Enter topic: `best productivity tools for remote teams`
   - Click "Generate Article"
   - Watch the progress in real-time
   - View the generated article when complete

2. **Via API**
   ```bash
   # Create job
   curl -X POST http://localhost:8000/api/v1/jobs \
     -H "Content-Type: application/json" \
     -d '{
       "topic": "best productivity tools for remote teams",
       "target_word_count": 1500,
       "language": "en"
     }'
   
   # Copy the returned job ID
   # Check status (replace {JOB_ID})
   curl http://localhost:8000/api/v1/jobs/{JOB_ID}
   
   # Get article (when status is "completed")
   curl http://localhost:8000/api/v1/jobs/{JOB_ID}/article
   ```

## 🔧 Common Issues & Solutions

### Issue 1: Port Already in Use

**Error:** `Bind for 0.0.0.0:3000 failed: port is already allocated`

**Solution:**
```bash
# Stop conflicting services
sudo lsof -ti:3000 | xargs kill -9  # Linux/Mac
# OR change port in docker-compose.yml
```

### Issue 2: MySQL Connection Failed

**Error:** `Can't connect to MySQL server`

**Solution:**
```bash
# Check MySQL is running
docker-compose logs mysql

# Restart MySQL
docker-compose restart mysql

# Wait 30 seconds for MySQL to initialize
sleep 30

# Retry migrations
docker-compose exec backend alembic upgrade head
```

### Issue 3: Celery Worker Not Processing

**Error:** Jobs stuck in "pending" status

**Solution:**
```bash
# Check Celery logs
docker-compose logs celery-worker

# Restart Celery
docker-compose restart celery-worker

# Verify Redis is running
docker-compose ps redis
```

### Issue 4: Frontend Shows API Error

**Error:** Network error or CORS error in browser console

**Solution:**
```bash
# Check backend is running
curl http://localhost:8000/api/v1/health

# Check frontend .env
docker-compose exec frontend cat .env

# Restart both services
docker-compose restart backend frontend
```

### Issue 5: OpenAI API Error

**Error:** `Authentication failed` or `Invalid API key`

**Solution:**
1. Verify your API key is correct in `.env`
2. Check OpenAI account has credits
3. Restart backend after updating:
   ```bash
   docker-compose restart backend celery-worker
   ```

## 🛑 Stop Services

```bash
# Stop all services
docker-compose down

# Stop and remove volumes (WARNING: deletes database data)
docker-compose down -v
```

## 🔄 Restart Services

```bash
# Restart all services
docker-compose restart

# Restart specific service
docker-compose restart backend
```

## 📊 Monitor Services

### View Resource Usage
```bash
docker stats
```

### View Service Logs in Real-Time
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend --tail=100
```

## 🧹 Clean Up

### Remove Everything (Complete Reset)
```bash
# Stop and remove containers, networks, volumes
docker-compose down -v

# Remove images
docker-compose down --rmi all

# Remove unused Docker resources
docker system prune -a
```

## 🔐 Security Notes

### Before Production

1. **Change default passwords** in `.env`:
   ```env
   MYSQL_ROOT_PASSWORD=<strong-password>
   MYSQL_PASSWORD=<strong-password>
   ```

2. **Never commit** `.env` file to version control

3. **Use environment-specific configs**:
   - `.env.development`
   - `.env.production`

4. **Enable authentication** on API endpoints

5. **Use HTTPS** in production

## 📚 Next Steps

- Read [README.md](./README.md) for full documentation
- Check [examples/api_usage.md](./examples/api_usage.md) for API examples
- Review [backend/README.md](./backend/README.md) for backend details
- Review [frontend/README.md](./frontend/README.md) for frontend details

## 💡 Tips

1. **First Build Takes Time**: Initial `docker-compose up` may take 5-10 minutes to download images and build containers.

2. **MySQL Initialization**: MySQL needs 30-60 seconds to initialize on first start.

3. **Log Monitoring**: Keep logs running in a separate terminal while testing:
   ```bash
   docker-compose logs -f
   ```

4. **Development Workflow**:
   - Code changes in `backend/` auto-reload (FastAPI reload)
   - Code changes in `frontend/` auto-reload (Vite HMR)
   - No need to restart containers for code changes

5. **Database Persistence**: Your MySQL data persists in a Docker volume. Use `docker-compose down -v` only if you want to start fresh.

## 🆘 Getting Help

If you encounter issues:

1. **Check logs**: `docker-compose logs -f`
2. **Verify all services are up**: `docker-compose ps`
3. **Check Docker resources**: `docker stats`
4. **Review configuration**: Ensure `.env` is properly set
5. **Check ports**: Ensure 3000, 8000, 3306, 6379 are available

## ✅ Success Checklist

- [ ] Docker and Docker Compose installed
- [ ] OpenAI API key added to `.env`
- [ ] All services running (`docker-compose ps`)
- [ ] Backend health check passes
- [ ] Frontend loads in browser
- [ ] Database migrations applied
- [ ] Successfully created a test job
- [ ] Article generation completed

---

**Congratulations! You're all set up! 🎉**

Now visit http://localhost:3000 and start generating SEO-optimized articles!

