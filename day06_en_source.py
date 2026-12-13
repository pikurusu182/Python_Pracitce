import csv
from decimal import Decimal
from pathlib import Path

import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"
res = requests.get(url, timeout=10)
res.raise_for_status()
res.encoding = res.apparent_encoding

soup = BeautifulSoup(res.text, "html.parser")
products = []

for item in soup.select("article.product_pod"):
    title_element = item.select_one("h3 a")
    price_element = item.select_one(".price_color")
    availability_element = item.select_one(".availability")

    if title_element is None or price_element is None or availability_element is None:
        raise ValueError("A product is missing its title, price, or availability.")

    title = " ".join(
        (title_element.get("title") or title_element.get_text()).split()
    )
    price_text = " ".join(price_element.get_text().split())
    price = Decimal(price_text.replace("£", ""))

    if price <= Decimal("40"):
        products.append(
            {
                "title": title,
                "price": price_text,
                "availability": " ".join(availability_element.get_text().split()),
            }
        )

output_path = Path("output/day06_en_items.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)
with output_path.open("w", newline="", encoding="utf-8-sig") as csv_file:
   writer = csv.DictWriter(
       csv_file, fieldnames=["title", "price", "availability"]
   )
   writer.writeheader()
   writer.writerows(products)

print(f"Saved {len(products)} items to {output_path}")
print("Sample (up to 3 items):")
for product in products[:3]:
   print(product)
