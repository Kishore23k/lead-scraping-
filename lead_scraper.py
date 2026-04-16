import pandas as pd
import random

# 🔥 STEP 1: Paste your manually collected leads here
data = [
    {"Business Name": "FitZone Gym", "Category": "Gym", "Website": "N/A"},
    {"Business Name": "Glow Salon", "Category": "Salon", "Website": "N/A"},
    {"Business Name": "Cafe Brew", "Category": "Cafe", "Website": "N/A"},
]

# 🤖 AI Pitch Generator
def generate_pitch(name, category):
    templates = [
        f"Hi {name}, I saw your {category} business. We help automate customer responses using AI.",
        f"Hello {name}, your {category} service looks great. Want to grow using AI tools?",
    ]
    return random.choice(templates)

# 🔥 PROCESSING
leads = []

for item in data:
    leads.append({
        "Business Name": item["Business Name"],
        "Category": item["Category"],
        "Website": item["Website"],
        "Status": "Verified",
        "AI Pitch": generate_pitch(item["Business Name"], item["Category"])
    })

df = pd.DataFrame(leads)

print("Total Leads:", len(df))

df.to_csv("final_leads.csv", index=False)

print("✅ Lead system ready")