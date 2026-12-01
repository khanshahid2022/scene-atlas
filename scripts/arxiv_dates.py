#!/usr/bin/env python3
"""Print the exact arXiv v1 submission date (dd/mm/yyyy) for each arXiv paper in data/entries.yaml.

Run this on your own machine (needs internet):
    pip install pyyaml
    python scripts/arxiv_dates.py

Then copy the dates into data/entries.yaml and re-run scripts/build.py.
"""
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NS = {"a": "http://www.w3.org/2005/Atom"}


def arxiv_id(url):
    m = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", url or "")
    return m.group(1) if m else None


def main():
    data = yaml.safe_load((ROOT / "data" / "entries.yaml").read_text(encoding="utf-8"))
    for e in data["entries"]:
        aid = arxiv_id(e.get("links", {}).get("paper"))
        if not aid:
            continue
        url = f"http://export.arxiv.org/api/query?id_list={aid}"
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                root = ET.fromstring(r.read())
            published = root.find("a:entry/a:published", NS).text[:10]  # YYYY-MM-DD, v1 date
            y, m, d = published.split("-")
            print(f"{e['id']:<22} {aid:<12} {d}/{m}/{y}   (yaml currently: {e['date']})")
        except Exception as exc:  # network or parse problem
            print(f"{e['id']:<22} {aid:<12} ERROR {exc}")


if __name__ == "__main__":
    main()
