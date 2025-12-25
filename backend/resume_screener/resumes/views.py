import os
import logging
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

from .parser import extract_text_from_file, extract_skills
from .elastic import create_index, index_resume, search_resume, is_connected

logger = logging.getLogger(__name__)

# Ensure media directory exists
os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

# Initialize Elasticsearch index on startup
try:
    create_index()
except Exception as e:
    logger.error(f"Failed to initialize Elasticsearch index: {e}")

ALLOWED_EXTENSIONS = {'pdf', 'docx'}

@csrf_exempt
def upload_resume(request):
    """Upload and process a resume file"""
    if request.method != "POST":
        return JsonResponse({"error": "Method not allowed"}, status=405)
    
    try:
        if not is_connected():
            return JsonResponse(
                {"error": "Elasticsearch is not available"},
                status=503
            )
        
        if "resume" not in request.FILES:
            return JsonResponse({"error": "No resume file provided"}, status=400)
        
        file = request.FILES["resume"]
        
        # Validate file extension
        file_ext = file.name.split('.')[-1].lower()
        if file_ext not in ALLOWED_EXTENSIONS:
            return JsonResponse(
                {"error": f"File type not allowed. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"},
                status=400
            )
        
        # Validate file size (max 10MB)
        if file.size > 10 * 1024 * 1024:
            return JsonResponse({"error": "File size exceeds 10MB limit"}, status=400)
        
        file_path = os.path.join(settings.MEDIA_ROOT, file.name)
        
        # Save file
        with open(file_path, "wb+") as f:
            for chunk in file.chunks():
                f.write(chunk)
        
        # Extract text and skills
        text = extract_text_from_file(file_path)
        if not text:
            return JsonResponse(
                {"error": "Could not extract text from file"},
                status=400
            )
        
        skills = extract_skills(text)
        
        # Index in Elasticsearch
        index_resume(file.name, skills, text)
        
        return JsonResponse({
            "message": "Resume uploaded successfully",
            "filename": file.name,
            "skills": skills,
            "text_length": len(text)
        }, status=201)
    
    except Exception as e:
        logger.error(f"Error uploading resume: {e}")
        return JsonResponse(
            {"error": f"Error processing resume: {str(e)}"},
            status=500
        )

@csrf_exempt
def search_candidate(request):
    """Search for candidates by skill"""
    try:
        if not is_connected():
            return JsonResponse(
                {"error": "Elasticsearch is not available"},
                status=503
            )
        
        skill = request.GET.get("skill", "").strip()
        if not skill:
            return JsonResponse({"error": "Skill parameter is required"}, status=400)
        
        results = search_resume(skill)
        
        data = []
        for r in results:
            data.append({
                "id": r["_id"],
                "name": r["_source"]["name"],
                "skills": r["_source"]["skills"],
                "score": r["_score"]
            })
        
        return JsonResponse({
            "skill": skill,
            "count": len(data),
            "results": data
        })
    
    except Exception as e:
        logger.error(f"Error searching candidates: {e}")
        return JsonResponse(
            {"error": f"Error searching: {str(e)}"},
            status=500
        )

def health(request):
    """Health check endpoint"""
    es_connected = is_connected()
    return JsonResponse({
        "status": "healthy" if es_connected else "degraded",
        "elasticsearch": "connected" if es_connected else "disconnected"
    })
