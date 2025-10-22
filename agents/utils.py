import json, os

def load_icp(filepath):
    with open(filepath, "r") as f:
        return json.load(f)

def save_results(data, filepath):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

def assign_confidence(company):
    industry_match = 1.0 if company.get("industry") else 0.5
    hiring_signal = 1.0 if company.get("signals", {}).get("recent_hiring") else 0.0
    tech_match = 1.0 if len(company.get("tech_stack", [])) > 0 else 0.0

    return round(0.4 * industry_match + 0.3 * hiring_signal + 0.3 * tech_match, 2)


