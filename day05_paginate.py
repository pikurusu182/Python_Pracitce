

from pathlib import Path
import time

import pandas as pd
import requests
from bs4 import BeautifulSoup

base_url = "https://webscraper.io/test-sites/pagination"
page = 1
max_page = 3
all_dfs = []

while page <= max_page:
    print(f"{page}ページ目を取得中...")
    res = requests.get(base_url, params={"page": page}, timeout=10)
    res.raise_for_status()

    soup = BeautifulSoup(res.text, "html.parser")
    items_container = soup.select_one(".test-items-container")
    if items_container is None:
        raise ValueError("商品一覧が見つかりませんでした")

    records = []
    for card in items_container.select(".sitemap-card"):
        title_link = card.select_one("h3 a")
        if title_link is None:
            raise ValueError("商品名のリンクが見つかりませんでした")

        details = {}
        for detail in card.select("p.card-text"):
            label = detail.select_one("b")
            if label is not None:
                field = label.get_text(strip=True).rstrip(":").lower().replace(" ", "_")
                value = detail.get_text(" ", strip=True)[len(label.get_text(" ", strip=True)):]
                details[field] = value.strip()

        description = card.select_one("p.description")
        availability = card.select_one(".availability .badge")
        price = card.select_one("[itemprop='price']")
        records.append({
            "title": title_link.get_text(strip=True),
            "url": title_link.get("href", ""),
            "description": description.get_text(strip=True) if description else "",
            "year": details.get("year", ""),
            "country_of_origin": details.get("country_of_origin", ""),
            "mileage": details.get("mileage", ""),
            "availability": availability.get_text(" ", strip=True) if availability else "",
            "price": price.get_text(" ", strip=True) if price else "",
        })

    all_dfs.append(pd.DataFrame(records))

    if page == max_page:
        print("全ページ取得済み")

    if page < max_page:
        time.sleep(1.5)
    page += 1

df = pd.concat(all_dfs, ignore_index=True)
output_path = Path("output/day05_combined.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False, encoding="utf-8-sig")
print(f"{len(df)}件を {output_path} に保存しました")
