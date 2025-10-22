import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("APOLLO_API_KEY")
BASE_URL = "https://api.apollo.io/v1"

def search_companies(icp):
    """
    Fetch matching companies based on ICP filters using Apollo API (Free-tier version)
    """
    headers = {
        "Content-Type": "application/json",
        "X-Api-Key": API_KEY
    }

    payload = {
        "q_organization_keyword_tags": icp.get("keywords", []),
        "organization_num_employees_ranges": [f"{icp.get('employee_count_min', 100)}+"],
        "organization_industry_tag_names": icp.get("industry", []),
        "organization_locations": icp.get("geography", []),
        "page": 1
    }

    url = f"{BASE_URL}/organizations/search"
    response = requests.post(url, json=payload, headers=headers)

    if response.status_code != 200:
        print("Error:", response.text)
        return []

    data = response.json()
    results = []

    for org in data.get("organizations", []):
        company_info = {
            "company_name": org.get("name"),
            "domain": org.get("website_url"),
            "industry": org.get("industry"),
            "revenue": org.get("estimated_annual_revenue"),
            "employee_count": org.get("num_employees"),
            "contacts": [],  # free tier doesn’t provide contacts
            "source": ["Apollo"]
        }
        results.append(company_info)

    return results


