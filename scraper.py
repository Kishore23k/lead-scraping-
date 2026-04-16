import requests
from bs4 import BeautifulSoup
import pandas as pd

books = []

headers = {
    "User-Agent": "Mozilla/5.0"
}

for page in range(1, 6):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    items = soup.select("article.product_pod")

    print(f"Page {page} Items:", len(items))

    for item in items:
        title = item.select_one("h3 a")["title"]
        price = item.select_one(".price_color").text
        availability = item.select_one(".availability").text.strip()

        books.append({
            "Title": title,
            "Price": price,
            "Availability": availability
        })

df = pd.DataFrame(books)

print("Total Rows:", len(df))

df.to_csv("/Users/apple/Desktop/Freelance_AI/Lead_Scraper/output_books.csv", index=False)

print("✅ Multi-page scraping completed!")