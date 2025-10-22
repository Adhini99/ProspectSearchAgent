import os
import requests
from dotenv import load_dotenv

load_dotenv()
SERP_API_KEY = os.getenv("SERP_API_KEY")

def fetch_hiring_signal(company_name):
    """
    Uses SerpAPI to check if company is actively hiring for data-related roles.
    """
    url = "https://serpapi.com/search.json"
    params = {
        "engine": "google_jobs",
        "q": f"{company_name} data scientist OR data engineer OR analytics",
        "api_key": SERP_API_KEY
    }

    response = requests.get(url, params=params)
    if response.status_code != 200:
        return False

    data = response.json()
    job_results = data.get("jobs_results", [])
    return len(job_results) > 0
