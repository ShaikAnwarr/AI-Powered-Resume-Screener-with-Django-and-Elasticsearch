# AI-Powered Resume Screener with Django and Elasticsearch

A Django-based application that ingests uploaded resumes (PDF/DOCX), extracts key skills and experience using spaCy NLP, indexes them in Elasticsearch, and enables recruiters to search for candidates by skills or roles.

## Overview

This project provides a complete resume screening system with the following capabilities:
- **Resume Ingestion**: Upload and process PDF and DOCX resume files
- **Skill Extraction**: Automatically extract skills and experience using spaCy NLP
- **Full-Text Search**: Index and search resumes in Elasticsearch by skills, roles, and experience
- **Recruiter Interface**: REST API for searching and filtering candidates

## Technologies Used

- **Backend**: Python 3.13, Django 4.2
- **NLP**: spaCy (en_core_web_sm model)
- **Search Engine**: Elasticsearch 8.11.1
- **File Processing**: pdfminer.six (PDF), python-docx (DOCX)
- **Containerization**: Docker & Docker Compose

## Project Structure

```
resume_screener/
├── backend/                          # Django application
│   ├── resume_screener/              # Project settings
│   │   ├── settings.py               # Django configuration
│   │   ├── urls.py                   # URL routing
│   │   ├── wsgi.py                   # WSGI application
│   │   └── asgi.py                   # ASGI application
│   ├── resumes/                      # Resume app
│   │   ├── views.py                  # API endpoints
│   │   ├── parser.py                 # Resume parsing logic
│   │   ├── elastic.py                # Elasticsearch integration
│   │   ├── urls.py                   # App URLs
│   │   ├── models.py                 # Database models
│   │   └── management/commands/      # Custom commands
│   │       └── download_spacy_model.py
│   ├── manage.py                     # Django CLI
│   ├── Dockerfile                    # Docker image
│   └── requirements.txt              # Python dependencies
├── sample_resumes/                   # Sample resume files for testing
├── screenshots/                      # UI screenshots
├── docker-compose.yml                # Docker services configuration
├── requirements.txt                  # Project dependencies
├── .env.example                      # Environment variables template
├── .gitignore                        # Git ignore rules
└── README.md                         # This file
```

## Setup & Installation

### Prerequisites
- Python 3.11+
- Docker & Docker Compose
- Git

### Option 1: Docker Setup (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd resume_screener

# Start Elasticsearch
docker-compose up -d

# Wait for Elasticsearch to be ready (10-15 seconds)
docker-compose logs elasticsearch

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Navigate to backend and run migrations
cd backend
python manage.py migrate

# Start Django server
python manage.py runserver 0.0.0.0:8000
```

### Option 2: Local Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Start Elasticsearch separately (requires Docker)
docker-compose up -d elasticsearch

# Run migrations
cd backend
python manage.py migrate

# Start server
python manage.py runserver 0.0.0.0:8000
```

## API Endpoints

### 1. Health Check
```http
GET /api/health/

Response:
{
  "status": "healthy",
  "elasticsearch": "connected"
}
```

### 2. Upload Resume
```http
POST /api/upload/
Content-Type: multipart/form-data

Parameters:
- resume: Resume file (PDF or DOCX, max 10MB)

Response (201):
{
  "message": "Resume uploaded successfully",
  "filename": "john_doe.pdf",
  "skills": ["python", "django", "elasticsearch"],
  "text_length": 2048
}

Errors:
- 400: Invalid file type or size exceeds limit
- 503: Elasticsearch unavailable
- 500: Processing error
```

### 3. Search Candidates
```http
GET /api/search/?skill=python

Response:
{
  "skill": "python",
  "count": 3,
  "results": [
    {
      "id": "1",
      "name": "john_doe.pdf",
      "skills": ["python", "django"],
      "score": 2.5
    }
  ]
}
```

## Key Features

### Resume Parsing
- Extracts text from PDF and DOCX files
- Handles various resume formats
- Robust error handling for corrupted files

### Skill Extraction
- Uses pattern matching to identify technical skills
- Supports 20+ programming languages and frameworks
- Extensible skill database

### Search Capabilities
- Full-text search on resume content
- Filter by extracted skills
- Relevance scoring
- Pagination support

### Supported Skills
Programming Languages: Python, Java, JavaScript, SQL, C++
Frameworks: Django, React, Node.js, Spring, Laravel
Tools & Platforms: Docker, Kubernetes, AWS, Azure, Git
Specializations: Machine Learning, NLP, Microservices, REST API

## Configuration

### Environment Variables
Create `.env` file in root directory:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
ELASTICSEARCH_HOST=localhost:9200
```

### Database
- Default: SQLite (suitable for development)
- For production: Configure PostgreSQL in settings.py

### File Upload
- Maximum file size: 10MB
- Supported formats: .pdf, .docx
- Storage location: `backend/media/` folder

## Development Workflow

### Running Tests
```bash
cd backend
python manage.py test
```

### Creating Super User
```bash
cd backend
python manage.py createsuperuser
```

### Accessing Django Admin
Navigate to `http://localhost:8000/admin`

### View Application Logs
```bash
# Django logs
tail -f backend/debug.log

# Elasticsearch logs
docker-compose logs -f elasticsearch
```

## Deployment

### Using Gunicorn
```bash
pip install gunicorn
cd backend
gunicorn resume_screener.wsgi:application --bind 0.0.0.0:8000
```

### Production Checklist
- [ ] Set DEBUG=False
- [ ] Configure strong SECRET_KEY
- [ ] Use PostgreSQL instead of SQLite
- [ ] Set up proper ALLOWED_HOSTS
- [ ] Use SSL/HTTPS
- [ ] Configure proper logging
- [ ] Set up monitoring and alerts

## Troubleshooting

### spaCy Model Not Found
```bash
python -m spacy download en_core_web_sm
# Or via Django command
cd backend && python manage.py download_spacy_model
```

### Elasticsearch Connection Failed
```bash
# Check if Elasticsearch is running
docker-compose logs elasticsearch

# Restart Elasticsearch
docker-compose restart elasticsearch

# Verify connection
curl http://localhost:9200
```

### Port Already in Use
```bash
# Django on different port
python manage.py runserver 0.0.0.0:8001

# Or kill existing process
# Windows: netstat -ano | findstr :8000
# Linux: lsof -i :8000
```

### Media Directory Permission Issues
```bash
# Create media directory
mkdir -p backend/media

# Fix permissions (Linux/Mac)
chmod 755 backend/media
```

## Testing the API

### Upload a Resume
```bash
curl -X POST -F "resume=@sample_resume.pdf" http://localhost:8000/api/upload/
```

### Search for Candidates
```bash
curl "http://localhost:8000/api/search/?skill=python"
```

### Check Health
```bash
curl http://localhost:8000/api/health/
```

## Performance Optimization

### Elasticsearch Tuning
- Index refresh interval: Adjust for your use case
- Shard allocation: Configure based on data volume
- Mapping optimization: Optimize field types

### Django Optimization
- Enable query caching
- Use database connection pooling
- Implement request/response compression

## Security Best Practices

- **Input Validation**: All file uploads are validated
- **Rate Limiting**: Implement for production
- **HTTPS**: Use SSL/TLS in production
- **Authentication**: Add user authentication layer
- **File Scanning**: Integrate antivirus scanning for uploads

## Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -am 'Add new feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Submit pull request

## Sample Data

Sample resumes are provided in the `sample_resumes/` directory for testing the application.

## Screenshots

Application screenshots and UI examples are available in the `screenshots/` directory.

## License

This project is licensed under the MIT License.

## Support & Documentation

For detailed setup instructions, API documentation, and troubleshooting:
- Check the inline code comments
- Review Django documentation: https://docs.djangoproject.com/
- Review Elasticsearch documentation: https://www.elastic.co/guide/
- Review spaCy documentation: https://spacy.io/

## Deliverables Checklist

- ✅ Django project code with REST API
- ✅ Elasticsearch index setup and integration
- ✅ Resume parsing scripts (parser.py)
- ✅ Sample resumes in `sample_resumes/` directory
- ✅ Search API endpoints
- ✅ Deployment documentation
- ✅ Docker containerization
- ✅ README with complete setup and usage instructions
