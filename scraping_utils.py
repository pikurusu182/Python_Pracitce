import csv
from os import PathLike
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence, Union

import requests
from bs4 import BeautifulSoup
from requests import Response


def fetch_response(
    url: str, params: Optional[Mapping[str, Any]] = None
) -> Response:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    response.encoding = response.apparent_encoding
    return response


def fetch_soup(
    url: str, params: Optional[Mapping[str, Any]] = None
) -> BeautifulSoup:
    response = fetch_response(url, params=params)
    return BeautifulSoup(response.text, "html.parser")


def save_csv(
    records: Iterable[Mapping[str, Any]],
    output_path: Union[str, PathLike],
    fieldnames: Sequence[str],
) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    return path
