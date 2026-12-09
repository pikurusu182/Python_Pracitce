

import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://webscraper.io/test-sites/tables"
res = requests.get(url, timeout=10)
res.raise_for_status()

soup = BeautifulSoup(res.text, "html.parser")
tables = soup.select("table.table")

if not tables:
    raise ValueError("対象のテーブルが見つかりませんでした")

header_row = tables[0].select_one("thead tr")
if header_row is None:
    raise ValueError("テーブルのヘッダー行が見つかりませんでした")

headers = [cell.get_text().strip() for cell in header_row.select("th")]
rows = []
for table in tables:
    rows.extend(
        [cell.get_text().strip() for cell in row.select("th, td")]
        for row in table.select("tbody tr")
    )
rows = [row for row in rows if any(cell for cell in row)]

df = pd.DataFrame(rows, columns=headers)
df.to_csv("output/day04_table.csv", index=False, encoding="utf-8-sig")
