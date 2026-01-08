# AI News Analyzer - Fake News Detection System

A comprehensive web application for detecting fake news using AI-powered analysis with Hugging Face transformers.

## Features

- **Fake News Detection**: Real-time classification with confidence scores (0-100%)
- **Multiple Input Methods**: Text paste, URL fetching, and file upload (.txt)
- **AI-Powered Analysis**:
  - Article summarization (40-80 words)
  - Named entity recognition (people, organizations, locations)
  - Sentiment analysis
  - Explainability with confidence reasoning
- **Source Credibility**: Basic domain safety heuristics
- **User Authentication**: JWT-based auth with anonymous quick-check mode
- **Analysis History**: Track and review past analyses
- **Modern UI**: Responsive mobile-first design with Tailwind CSS

## Tech Stack

### Frontend
- React 18 + TypeScript
- Vite
- Tailwind CSS
- React Router
- Axios

### Backend
- Python 3.11
- FastAPI
- PostgreSQL + SQLAlchemy
- Alembic (migrations)
- Hugging Face Transformers
- JWT Authentication

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL database

### Backend Setup

1. Install Python dependencies:
```bash
cd backend
pip install -r requirements.txt
```

2. Run database migrations:
```bash
alembic upgrade head
```

3. Start the backend server:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

### Frontend Setup

1. Install dependencies:
```bash
cd frontend
npm install
```

2. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5000`

## Environment Variables

Create a `.env` file in the backend directory:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/ai_news_analyzer
SECRET_KEY=your-secret-key-here
HF_API_TOKEN=your-huggingface-api-token (optional for better rate limits)
```

## API Endpoints

- `POST /api/auth/signup` - Create new user account
- `POST /api/auth/login` - User login
- `POST /api/analyze` - Analyze text/URL/file for fake news
- `GET /api/history` - Get user's analysis history
- `GET /api/health` - Health check endpoint

## Project Structure

```
ai-news-analyzer/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   ├── auth.py
│   │   │   ├── analyze.py
│   │   │   └── history.py
│   │   ├── models/
│   │   │   └── database.py
│   │   ├── services/
│   │   │   ├── ml_service.py
│   │   │   ├── auth_service.py
│   │   │   └── text_extraction.py
│   │   ├── db/
│   │   │   └── session.py
│   │   └── core/
│   │       └── config.py
│   ├── alembic/
│   ├── requirements.txt
│   └── alembic.ini
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── types/
│   │   └── App.tsx
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Disclaimer

**Important**: AI predictions are advisory only. Always verify information before taking action based on the analysis results.

## License

MIT
