# Quick Start Guide

## Prerequisites
- Python 3.8+
- Docker & Docker Compose
- Git

## Setup (One-time)

### 1. Clone the repository
```bash
git clone <repository-url>
cd resume_screener
```

### 2. Create virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Download spaCy model
```bash
cd backend
python manage.py download_spacy_model
cd ..
```

## Running the Application

### Option 1: Use startup scripts (Recommended)

**Windows (CMD):**
```bash
RUN.bat
```

**Windows (PowerShell):**
```powershell
.\RUN.ps1
```

### Option 2: Manual startup

**Terminal 1 - Start Elasticsearch:**
```bash
docker-compose up -d
```

**Terminal 2 - Start Django server:**
```bash
cd backend
python manage.py runserver 0.0.0.0:8000
```

## Testing the API

### 1. Health Check
```bash
curl http://localhost:8000/api/health/
```

### 2. Upload Resume
```bash
curl -X POST -F "resume=@sample_resumes/resume1.pdf" \
  http://localhost:8000/api/upload/
```

### 3. Search by Skill
```bash
curl "http://localhost:8000/api/search/?skill=python"
```

## Project Structure

```
resume_screener/
├── backend/                    # Django backend
│   ├── manage.py              # Django CLI
│   ├── requirements.txt        # Python dependencies
│   ├── resume_screener/       # Django project
│   │   ├── settings.py        # Configuration
│   │   ├── urls.py            # URL routing
│   │   └── resumes/           # Resume app
│   │       ├── views.py       # API endpoints
│   │       ├── parser.py      # Resume parsing
│   │       └── elastic.py     # Elasticsearch integration
│   ├── media/                 # Uploaded files (git-ignored)
│   └── db.sqlite3            # Database (git-ignored)
├── sample_resumes/            # Test data
├── docker-compose.yml         # Elasticsearch container
├── .env.example              # Environment template
├── README.md                 # Full documentation
└── RUN.bat / RUN.ps1        # Startup scripts
```

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/health/` | Health check (verify Elasticsearch) |
| POST | `/api/upload/` | Upload and process resume |
| GET | `/api/search/?skill=X` | Search resumes by skill |

## Troubleshooting

### Elasticsearch connection refused
```bash
# Check if Docker is running
docker ps

# Start Elasticsearch
docker-compose up -d elasticsearch

# Check logs
docker-compose logs elasticsearch
```

### Port already in use
```bash
# Django on port 8000
python manage.py runserver 127.0.0.1:8001

# Elasticsearch on port 9200 - change ELASTICSEARCH_HOST
export ELASTICSEARCH_HOST=localhost:9201
```

### Import errors
```bash
# Ensure correct Python environment
which python  # or 'where python' on Windows

# Reinstall dependencies
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:
```
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
ELASTICSEARCH_HOST=localhost:9200
```

See `.env.example` for all options.

## Next Steps

1. Customize skill database in `backend/resume_screener/resumes/parser.py`
2. Add authentication to API endpoints
3. Deploy to production (see README.md for deployment guide)
4. Build a frontend UI
