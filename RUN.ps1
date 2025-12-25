#!/usr/bin/env pwsh
<#
.SYNOPSIS
    AI-Powered Resume Screener - Startup Script
.DESCRIPTION
    Starts both Elasticsearch in Docker and Django development server
#>

Write-Host "`n==============================================="
Write-Host "AI-Powered Resume Screener"
Write-Host "===============================================`n"

# Start Elasticsearch in Docker
Write-Host "[1/2] Starting Elasticsearch container..."
& docker-compose up -d elasticsearch
Start-Sleep -Seconds 3

# Check if Elasticsearch is running
Write-Host "[Checking Elasticsearch connection...]"
try {
    $response = Invoke-WebRequest -Uri "http://localhost:9200" -ErrorAction SilentlyContinue
    Write-Host "[OK] Elasticsearch is running`n"
} catch {
    Write-Host "[ERROR] Elasticsearch failed to start"
    Write-Host "Please ensure Docker is running and run: docker-compose up -d"
    Read-Host "Press Enter to exit"
    exit 1
}

# Start Django server
Write-Host "[2/2] Starting Django development server..."
Write-Host "Navigate to: http://localhost:8000/api/health/`n"

cd backend
$env:DJANGO_SETTINGS_MODULE = 'resume_screener.settings'
& ".\venv\Scripts\python.exe" manage.py runserver 0.0.0.0:8000
