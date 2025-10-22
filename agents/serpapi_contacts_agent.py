import os
import requests
from dotenv import load_dotenv

load_dotenv()
SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")

def fetch_contacts_from_serpapi(company_name):
    """
    Fetch potential contacts for a company using SerpAPI Google Search.
    Searches for LinkedIn profiles mentioning the company.
    """
    url = "https://serpapi.com/search.json"
    params = {
        "engine": "google",
        "q": f"{company_name} site:linkedin.com/in data science OR ai OR analytics",
        "api_key": SERPAPI_API_KEY,
        "num": 5  # fetch up to 5 contacts
    }

    response = requests.get(url, params=params)
    if response.status_code != 200:
        print(f"SerpAPI Contact Error ({company_name}): {response.text}")
        return []

    data = response.json()
    contacts = []
    for result in data.get("organic_results", []):
        title = result.get("title", "")
        link = result.get("link", "")
        snippet = result.get("snippet", "")

        # Attempt to extract a probable name from title
        name = title.split(" - ")[0].strip()
        contact = {
            "name": name,
            "title": snippet if snippet else "LinkedIn Profile",
            "email": None,
            "linkedin": link
        }
        contacts.append(contact)

    return contacts
