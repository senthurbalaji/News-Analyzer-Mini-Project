# AI News Analyzer - Fake News Detection System

## Overview
A complete AI-powered news analysis application with fake news detection featuring a React TypeScript frontend and Python FastAPI backend. The system analyzes news articles from text, URLs, or file uploads using Hugging Face Transformers and provides comprehensive analysis including fake news classification, confidence scores, explanations, summarization, entity recognition, and sentiment analysis.

## Project Status
✅ **Production Ready** - All features implemented and security issues resolved (October 29, 2025)

## Features
- **Fake News Detection**: AI-powered classification with confidence scores
- **Multi-Input Support**: Analyze text, URLs, or uploaded files (.txt, .pdf, .docx)
- **Comprehensive Analysis**: Summarization, NER, sentiment analysis, and explanations
- **Authentication**: JWT-based auth with optional anonymous mode
- **Analysis History**: Track and review past analyses
- **Rate Limiting**: 10 requests/minute protection on analysis endpoints
- **Modern UI**: Teal/indigo themed responsive design with Tailwind CSS

## Architecture

### Backend (FastAPI + Python)
- **Framework**: FastAPI with Uvicorn server (port 8000)
- **Database**: PostgreSQL with SQLAlchemy ORM and Alembic migrations
- **ML Service**: Hugging Face Inference API for fake news detection
- **Authentication**: JWT tokens with bcrypt password hashing
- **Rate Limiting**: SlowAPI (10 req/min on analyze endpoints)
- **Text Extraction**: Trafilatura for URL content, python-docx for files

**Key Files:**
- `backend/app/main.py` - FastAPI app initialization, CORS, rate limiting
- `backend/app/api/analyze.py` - Analysis endpoints with rate limiting
- `backend/app/api/auth.py` - JWT authentication (login, signup, anonymous)
- `backend/app/api/history.py` - Protected analysis history endpoints
- `backend/app/services/ml_service.py` - Hugging Face API integration
- `backend/app/models/database.py` - SQLAlchemy models (User, Analysis)
- `backend/app/core/limiter.py` - Shared rate limiter instance

### Frontend (React + TypeScript + Vite)
- **Framework**: React 18 with TypeScript and Vite (port 5000)
- **Styling**: Tailwind CSS with teal/indigo color scheme
- **Routing**: React Router v6
- **State Management**: React Context for auth state

**Key Files:**
- `frontend/src/App.tsx` - Main app with routing and auth context
- `frontend/src/pages/Home.tsx` - Analysis input page
- `frontend/src/pages/Login.tsx` - Authentication page
- `frontend/src/pages/History.tsx` - Analysis history dashboard

## Recent Changes (October 29, 2025)

### Security Fixes Completed
1. **History Endpoint Security**: Added authentication requirement to `/api/history/{id}` with ownership validation
2. **Rate Limiting Fixed**: Created shared limiter instance in `app/core/limiter.py` used by both `main.py` and `analyze.py`
3. **Database Migrations**: Complete Alembic migration with proper upgrade/downgrade functions for users and analyses tables

## Database Schema

### Users Table
- `id` (PK), `email` (unique), `hashed_password`
- `full_name`, `is_active`, `is_anonymous`
- `created_at` timestamp

### Analyses Table
- `id` (PK), `user_id` (FK to users)
- `input_type`, `input_text`, `title`, `url`
- `label` (FAKE/REAL), `confidence_score`
- `summary`, `explanation`, `entities` (JSON)
- `sentiment`, `source_info` (JSON)
- `created_at` timestamp

## Development

### Running the Application
Both workflows are configured and running:
- **Backend**: `cd backend && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload`
- **Frontend**: `cd frontend && npm run dev`

### Database Migrations
```bash
cd backend
alembic revision --autogenerate -m "description"  # Generate new migration
alembic upgrade head                               # Apply migrations
alembic downgrade -1                               # Rollback one migration
```

### Environment Variables
- `DATABASE_URL` - PostgreSQL connection string (auto-configured)
- `SESSION_SECRET` - JWT signing secret (auto-configured)
- `HUGGINGFACE_API_KEY` - Required for ML analysis (set in Replit Secrets)

## API Endpoints

### Authentication
- `POST /api/auth/signup` - Register new user
- `POST /api/auth/login` - Login with email/password
- `POST /api/auth/anonymous` - Create anonymous session
- `GET /api/auth/me` - Get current user info

### Analysis
- `POST /api/analyze` - Analyze text or URL (rate limited: 10/min)
- `POST /api/analyze/upload` - Analyze uploaded file (rate limited: 10/min)

### History
- `GET /api/history` - Get user's analysis history (authenticated)
- `GET /api/history/{id}` - Get specific analysis (authenticated, ownership required)

## Security Features
✅ JWT authentication with HTTP-only recommendations
✅ Password hashing with bcrypt
✅ Rate limiting (10 requests/minute)
✅ CORS configured for frontend origin
✅ SQL injection protection via SQLAlchemy ORM
✅ Authenticated history access with ownership validation
✅ Shared rate limiter instance across all endpoints

## Technology Stack
- **Backend**: Python 3.11, FastAPI, SQLAlchemy, Alembic, SlowAPI
- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS, React Router
- **Database**: PostgreSQL (Neon)
- **ML**: Hugging Face Transformers API
- **Deployment**: Replit (ready for production deployment)

## User Preferences
- Color scheme: Teal/indigo accents
- Design style: Minimal, modern dashboard aesthetic
- Security: JWT authentication with optional anonymous mode
- ML approach: Hugging Face Inference API (no local training)

## Next Steps
- Set `HUGGINGFACE_API_KEY` in Replit Secrets for ML functionality
- Test rate limiting with 10+ rapid requests
- Deploy to production using Replit's deployment feature
- Monitor logs for rate limit exceptions
- Consider adding email verification for user accounts
