from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import pandas as pd

# --- SETUP DRIVER ---
options = Options()
options.binary_location = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# --- SEARCH QUERIES ---
queries = ["gyms in Chennai", "salons in Chennai", "cafes in Chennai"]

all_leads = []

# --- SCRAPING LOOP ---
for query in queries:
    print(f"\n🚀 Scraping: {query}")

    driver.get(f"https://www.google.com/maps/search/{query}")
    time.sleep(5)

    # Scroll to load more businesses
    for _ in range(8):
        driver.execute_script("window.scrollBy(0, 2000);")
        time.sleep(2)

    results = driver.find_elements(By.CLASS_NAME, "Nv2PK")

    for r in results:
        try:
            name = r.find_element(By.CLASS_NAME, "qBF1Pd").text
        except:
            name = ""

        try:
            rating = r.find_element(By.CLASS_NAME, "MW4etd").text
        except:
            rating = "N/A"

        try:
            address = r.find_element(By.CLASS_NAME, "W4Efsd").text
        except:
            address = ""

        all_leads.append({
            "Name": name,
            "Rating": rating,
            "Address": address,
            "Category": query
        })

driver.quit()

# --- CREATE DATAFRAME ---
df = pd.DataFrame(all_leads)

# --- REMOVE DUPLICATES ---
df = df.drop_duplicates(subset=["Name"])

# --- REMOVE EMPTY NAMES ---
df = df[df["Name"] != ""]

# --- FILTER HIGH QUALITY LEADS ---
df = df[df["Rating"] != "N/A"]

# Convert rating to float safely
df["Rating"] = df["Rating"].astype(float)

# Keep only good businesses
df = df[df["Rating"] >= 3.5]

# --- ADD AI PITCH ---
df["AI Pitch"] = df.apply(
    lambda row: f"Hi {row['Name']}, I came across your {row['Category']} business in Chennai. "
                f"We help businesses like yours automate customer handling and increase bookings using AI. "
                f"Would you like a quick demo?",
    axis=1
)

# --- SAVE FILES ---
df.to_csv("master_leads.csv", index=False)
df.to_csv("premium_leads.csv", index=False)
df.to_csv("client_ready_leads.csv", index=False)

print("\n✅ FINAL LEADS:", len(df))
print("📁 Files saved: master_leads.csv, premium_leads.csv, client_ready_leads.csv")