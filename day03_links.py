from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

base_url = "https://books.toscrape.com/"
res = requests.get(base_url, timeout=10)
res.raise_for_status()

soup = BeautifulSoup(res.text, "html.parser")
items = soup.select("article.product_pod h3 a[href]")
seen_urls = set()

for a in items:
    href = (a.get("href") or "").strip()
    if not href or href == "#" or href.lower().startswith("javascript:"):
        continue

    absolute_url = urljoin(base_url, href)
    if absolute_url in seen_urls:
        continue
    seen_urls.add(absolute_url)

    text = a.get_text(strip=True)
    print(f"{text}: {absolute_url}")
