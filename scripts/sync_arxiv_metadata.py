#!/usr/bin/env python3
import csv
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "Paperlists.csv"
BATCH_SIZE = 40
FIELDS = [
    "first_submitted", "last_revised", "method", "title", "authors", "arxiv_id",
    "paper_url", "doi", "journal_reference", "primary_category", "code_url",
    "track", "scope", "backbone", "cache_unit", "reuse_mechanism", "policy",
    "training", "verified_on",
]
ATOM = "http://www.w3.org/2005/Atom"
ARXIV = "http://arxiv.org/schemas/atom"
NS = {"atom": ATOM, "arxiv": ARXIV}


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


def text(entry, path):
    return " ".join(entry.findtext(path, "", NS).split())


with CATALOG.open(encoding="utf-8", newline="") as handle:
    rows = list(csv.DictReader(handle))

metadata = {}
for start in range(0, len(rows), BATCH_SIZE):
    batch = rows[start:start + BATCH_SIZE]
    root = fetch([row["arxiv_id"] for row in batch])
    for entry in root.findall("atom:entry", NS):
        arxiv_id = entry.findtext("atom:id", "", NS).rsplit("/", 1)[-1].split("v", 1)[0]
        authors = [text(author, "atom:name") for author in entry.findall("atom:author", NS)]
        primary = entry.find("arxiv:primary_category", NS)
        metadata[arxiv_id] = {
            "first_submitted": entry.findtext("atom:published", "", NS)[:10],
            "last_revised": entry.findtext("atom:updated", "", NS)[:10],
            "title": text(entry, "atom:title"),
            "authors": "; ".join(authors),
            "doi": text(entry, "arxiv:doi"),
            "journal_reference": text(entry, "arxiv:journal_ref"),
            "primary_category": primary.attrib.get("term", "") if primary is not None else "",
        }
    time.sleep(3)

missing = [row["arxiv_id"] for row in rows if row["arxiv_id"] not in metadata]
if missing:
    raise SystemExit(f"Missing arXiv metadata: {', '.join(missing)}")

for row in rows:
    remote = metadata[row["arxiv_id"]]
    previous_date = row.get("first_submitted") or row.get("date")
    if previous_date and previous_date != remote["first_submitted"]:
        print(f"Corrected date {row['arxiv_id']}: {previous_date} -> {remote['first_submitted']}")
    row.update(remote)
    row["paper_url"] = f"https://arxiv.org/abs/{row['arxiv_id']}"
    row["verified_on"] = "2026-07-23"

rows.sort(key=lambda row: (row["first_submitted"], row["title"]))
with CATALOG.open("w", encoding="utf-8", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows({field: row.get(field, "") for field in FIELDS} for row in rows)
print(f"Synchronized {len(rows)} papers from arXiv.")
