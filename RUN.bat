@echo off
REM AI-Powered Resume Screener - Startup Script
REM This script starts both Elasticsearch and Django development server

echo.
echo ===============================================
echo AI-Powered Resume Screener
echo ===============================================
echo.

REM Start Elasticsearch in Docker
echo [1/2] Starting Elasticsearch container...
docker-compose up -d elasticsearch
timeout /t 3 /nobreak

REM Check if Elasticsearch is running
echo [Checking Elasticsearch connection...]
curl -s http://localhost:9200 > nul
if %errorlevel% neq 0 (
    echo ERROR: Elasticsearch failed to start
    echo Please ensure Docker is running and run: docker-compose up -d
    pause
    exit /b 1
)
echo [OK] Elasticsearch is running

echo.
echo [2/2] Starting Django development server...
echo Navigate to: http://localhost:8000/api/health/
echo.

cd backend
set DJANGO_SETTINGS_MODULE=resume_screener.settings
venv\Scripts\python.exe manage.py runserver 0.0.0.0:8000

pause
