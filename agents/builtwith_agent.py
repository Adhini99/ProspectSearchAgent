import os
import requests
from dotenv import load_dotenv

load_dotenv()
BUILTWITH_API_KEY = os.getenv("BUILTWITH_API_KEY")

def fetch_tech_stack(domain):
    """
    Fetches technologies used by the company website via BuiltWith API.
    """
    if not domain:
        return []
    domain = domain.replace("http://", "").replace("https://", "").replace("www.", "").strip("/")
    url = f"https://api.builtwith.com/v21/api.json?KEY={BUILTWITH_API_KEY}&LOOKUP={domain}"

    response = requests.get(url)
    if response.status_code != 200:
        return []

    data = response.json()
    tech = []
    for result in data.get("Results", []):
        for path in result.get("Paths", []):
            for tech_item in path.get("Technologies", []):
                tech.append(tech_item.get("Name"))
    return list(set(tech))
