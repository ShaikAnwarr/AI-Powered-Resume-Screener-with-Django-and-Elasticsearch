from pdfminer.high_level import extract_text
from docx import Document
import spacy
import logging
import os

logger = logging.getLogger(__name__)

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    logger.warning("spaCy model not found. Run: python manage.py download_spacy_model")
    nlp = None

SKILLS = [
    "python", "django", "machine learning", "deep learning",
    "sql", "elasticsearch", "docker", "nlp", "spacy",
    "java", "javascript", "react", "node.js", "aws", "azure",
    "git", "rest api", "microservices", "kubernetes", "pandas"
]

def extract_text_from_file(file_path):
    """Extract text from PDF or DOCX files"""
    try:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
            
        if file_path.endswith(".pdf"):
            return extract_text(file_path)
        elif file_path.endswith(".docx"):
            doc = Document(file_path)
            return " ".join([p.text for p in doc.paragraphs])
        else:
            raise ValueError(f"Unsupported file type: {file_path}")
    except Exception as e:
        logger.error(f"Error extracting text from {file_path}: {e}")
        raise

def extract_skills(text):
    """Extract skills from resume text"""
    try:
        if not text or not isinstance(text, str):
            return []
        
        text = text.lower()
        found = [skill for skill in SKILLS if skill in text]
        return list(set(found))
    except Exception as e:
        logger.error(f"Error extracting skills: {e}")
        return []
