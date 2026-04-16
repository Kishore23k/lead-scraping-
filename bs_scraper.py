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
    soup = BeautifulSoup(response.text, "html.parser")

    items = soup.select("article.product_pod")

    for item in items:
        title = item.select_one("h3 a")["title"]
        price = item.select_one(".price_color").text

        books.append({
            "Title": title,
            "Price": price
        })

df = pd.DataFrame(books)

print("Rows:", len(df))

df.to_csv("safe_data.csv", index=False)

print("✅ Static scraping done")