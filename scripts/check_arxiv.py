#!/usr/bin/env python3
import csv
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((ROOT / "Paperlists.csv").open(encoding="utf-8", newline="")))
NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
errors = []


def normalize(value):
    return " ".join(value.replace("$", "").split()).casefold()


def fetch(ids):
    query = urllib.parse.urlencode({"id_list": ",".join(ids), "max_results": len(ids)})
    request = urllib.request.Request(
        f"https://export.arxiv.org/api/query?{query}",
        headers={"User-Agent": "Awesome-Diffusion-Acceleration-Cache/1.0"},
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                return ET.parse(response).getroot()
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


for start in range(0, len(rows), 40):
    batch = rows[start:start + 40]
    root = fetch([row["arxiv_id"] for row in batch])
    metadata = {}
    for entry in root.findall("atom:entry", NS):
        arxiv_id = entry.findtext("atom:id", "", NS).rsplit("/", 1)[-1].split("v", 1)[0]
        authors = "; ".join(
            " ".join(author.findtext("atom:name", "", NS).split())
            for author in entry.findall("atom:author", NS)
        )
        primary = entry.find("arxiv:primary_category", NS)
        metadata[arxiv_id] = {
            "title": " ".join(entry.findtext("atom:title", "", NS).split()),
            "first_submitted": entry.findtext("atom:published", "", NS)[:10],
            "last_revised": entry.findtext("atom:updated", "", NS)[:10],
            "authors": authors,
            "doi": " ".join(entry.findtext("arxiv:doi", "", NS).split()),
            "journal_reference": " ".join(entry.findtext("arxiv:journal_ref", "", NS).split()),
            "primary_category": primary.attrib.get("term", "") if primary is not None else "",
        }
    for row in batch:
        remote = metadata.get(row["arxiv_id"])
        if not remote:
            errors.append(f"missing arXiv record: {row['arxiv_id']}")
            continue
        for field in ("first_submitted", "last_revised", "authors", "doi", "journal_reference", "primary_category"):
            if row[field] != remote[field]:
                errors.append(f"{field} mismatch {row['arxiv_id']}: {row[field]!r} != {remote[field]!r}")
        if normalize(row["title"]) != normalize(remote["title"]):
            errors.append(f"title mismatch {row['arxiv_id']}: {remote['title']}")
    time.sleep(3)
if errors:
    print("\n".join(f"ERROR: {message}" for message in errors), file=sys.stderr)
    raise SystemExit(1)
print(f"Verified titles, authors, dates, DOI, journal references, and categories for {len(rows)} papers.")
