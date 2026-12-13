# 7日間のWebスクレイピング学習

PythonでHTTPリクエストを送り、HTMLを解析して情報を表示・保存する練習用リポジトリです。教材用サイトの Books to Scrape と Web Scraper Test Sites を使用します。

各日スクリプトで共通するHTTP取得とCSV保存は [`scraping_utils.py`](./scraping_utils.py) にまとめています。HTTP取得ではタイムアウトを設定し、HTTPエラーを確認してからHTMLを解析します。CSVは出力先ディレクトリを作成し、Excelでも扱いやすいUTF-8 BOM付きで保存します。

## スクリプト一覧

| ファイル | 内容 | 出力 |
| --- | --- | --- |
| `day01_fetch_save.py` | Books to ScrapeのトップページHTMLを取得して保存 | `output/day01.html` |
| `day02_headlines.py` | トップページの商品名を表示 | ターミナル |
| `day03_links.py` | トップページの商品名と商品ページURLを表示 | ターミナル |
| `day04_table_to_csv.py` | Web Scraper Test SitesのテーブルをCSVに保存 | `output/day04_table.csv` |
| `day05_paginate.py` | ページネーションの先頭3ページから商品情報を取得して結合 | `output/day05_combined.csv` |
| `day06_en_source.py` | Books to Scrapeのトップページから£40以下の商品を抽出 | `output/day06_en_items.csv` |

## 必要なライブラリ

- `requests` — HTTPリクエスト
- `beautifulsoup4` — HTML解析（`bs4`としてインポート）
- `pandas` — 表形式データの整理とページ間データの結合

## 実行方法

Windows PowerShellでリポジトリのルートディレクトリを開き、仮想環境を作成して有効化します。

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install requests beautifulsoup4 pandas
```

実行したいスクリプトを個別に指定します。

```powershell
python day01_fetch_save.py
python day02_headlines.py
python day03_links.py
python day04_table_to_csv.py
python day05_paginate.py
python day06_en_source.py
```

スクリプトを実行したディレクトリを基準に `output/` へファイルが保存されます。必要な出力ディレクトリはスクリプトが作成します。

## 利用上の注意

- 実行にはインターネット接続が必要です。接続先サイトが停止している場合や、通信・HTTPエラーが発生した場合は実行に失敗します。
- 解析対象のHTML構造や商品情報はサイト側の変更で変わることがあります。セレクターやページ構造の確認が必要です。
- `day05_paginate.py` は各ページ取得の間に1.5秒待機します。アクセス先の利用条件を確認し、過度なリクエストを避けてください。
- これらは学習用サイトを対象にしたサンプルです。実際のサイトを利用する場合は、利用規約やアクセス制限を確認してください。
