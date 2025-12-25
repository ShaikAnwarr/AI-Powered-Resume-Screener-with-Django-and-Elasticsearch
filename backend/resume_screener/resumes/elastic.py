from elasticsearch import Elasticsearch
import os
import logging

logger = logging.getLogger(__name__)

ELASTICSEARCH_HOST = os.environ.get('ELASTICSEARCH_HOST', 'localhost:9200')
es = Elasticsearch([f"http://{ELASTICSEARCH_HOST}"])
INDEX = "resumes"

def is_connected():
    """Check if Elasticsearch is connected"""
    try:
        return es.ping()
    except Exception as e:
        logger.error(f"Elasticsearch connection error: {e}")
        return False

def create_index():
    """Create Elasticsearch index if it doesn't exist"""
    try:
        if not es.indices.exists(index=INDEX):
            es.indices.create(index=INDEX)
            logger.info(f"Index '{INDEX}' created successfully")
    except Exception as e:
        logger.error(f"Error creating index: {e}")

def index_resume(name, skills, text):
    """Index a resume document in Elasticsearch"""
    try:
        doc = {
            "name": name,
            "skills": skills,
            "content": text
        }
        result = es.index(index=INDEX, document=doc)
        logger.info(f"Resume '{name}' indexed with ID: {result['_id']}")
        return result
    except Exception as e:
        logger.error(f"Error indexing resume: {e}")
        raise

def search_resume(skill):
    """Search for resumes containing a specific skill"""
    try:
        query = {
            "query": {
                "match": {
                    "skills": skill
                }
            }
        }
        res = es.search(index=INDEX, body=query)
        return res["hits"]["hits"]
    except Exception as e:
        logger.error(f"Error searching resume: {e}")
        return []
