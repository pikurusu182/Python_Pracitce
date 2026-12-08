import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"
res = requests.get(url, timeout=10)
res.raise_for_status()

soup = BeautifulSoup(res.text, "html.parser")
items = soup.select("article.product_pod h3 a")

for idx, el in enumerate(items, start=1):
    print(f"{idx:02d}. {el.get_text(strip=True)}")
 