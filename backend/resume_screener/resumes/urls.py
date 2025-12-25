from django.urls import path
from .views import upload_resume, search_candidate, health

urlpatterns = [
    path("upload/", upload_resume, name="upload_resume"),
    path("search/", search_candidate, name="search_candidate"),
    path("health/", health, name="health"),
]
