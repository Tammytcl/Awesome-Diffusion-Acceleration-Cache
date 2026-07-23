#!/usr/bin/env python3
import csv
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "Paperlists.csv"
FIELDS = [
    "first_submitted", "last_revised", "method", "title", "authors", "arxiv_id",
    "paper_url", "doi", "journal_reference", "primary_category", "code_url",
    "track", "scope", "backbone", "cache_unit", "reuse_mechanism", "policy",
    "training", "verified_on",
]
ALLOWED_TRAINING = {"training-free", "learned", "distillation-compatible", "system", "mixed", "unspecified"}
ALLOWED_TRACKS = {"core", "systems", "adjacent", "survey/analysis"}
FORBIDDEN_LANGUAGE_MODEL_TERMS = ("diffusion llm", "diffusion language model", "diffusion large language model", "dllm", "d-llm", "block diffusion llm")


def error(message):
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


errors = 0
with CATALOG.open(encoding="utf-8", newline="") as handle:
    reader = csv.DictReader(handle)
    if reader.fieldnames != FIELDS:
        errors += error(f"unexpected columns: {reader.fieldnames}")
    rows = list(reader)

seen_ids, seen_titles = set(), set()
for line_number, row in enumerate(rows, 2):
    prefix = f"line {line_number}"
    for field in ("first_submitted", "last_revised", "verified_on"):
        if not re.fullmatch(r"20\d{2}-\d{2}-\d{2}", row[field]):
            errors += error(f"{prefix}: invalid {field} {row[field]!r}")
    try:
        submitted = date.fromisoformat(row["first_submitted"])
        revised = date.fromisoformat(row["last_revised"])
        verified = date.fromisoformat(row["verified_on"])
        if revised < submitted:
            errors += error(f"{prefix}: revision predates submission")
        if revised > verified:
            errors += error(f"{prefix}: revision is later than verification date")
    except ValueError:
        pass
    if not re.fullmatch(r"\d{4}\.\d{4,5}", row["arxiv_id"]):
        errors += error(f"{prefix}: invalid arXiv id {row['arxiv_id']!r}")
    if row["arxiv_id"] in seen_ids:
        errors += error(f"{prefix}: duplicate arXiv id {row['arxiv_id']}")
    if row["title"].casefold() in seen_titles:
        errors += error(f"{prefix}: duplicate title {row['title']}")
    seen_ids.add(row["arxiv_id"])
    seen_titles.add(row["title"].casefold())
    expected_url = f"https://arxiv.org/abs/{row['arxiv_id']}"
    if row["paper_url"] != expected_url:
        errors += error(f"{prefix}: paper_url must be {expected_url}")
    if not row["authors"].strip() or "et al." in row["authors"].casefold():
        errors += error(f"{prefix}: authors must contain the full arXiv author list")
    if not re.fullmatch(r"[a-z-]+\.[A-Z]{2}", row["primary_category"]):
        errors += error(f"{prefix}: invalid primary category {row['primary_category']!r}")
    if row["doi"] and not row["doi"].startswith("10."):
        errors += error(f"{prefix}: invalid DOI {row['doi']!r}")
    if row["code_url"] and not row["code_url"].startswith("https://"):
        errors += error(f"{prefix}: code_url must use HTTPS")
    for field in ("track", "scope", "backbone", "cache_unit", "reuse_mechanism", "policy", "training"):
        if not row[field].strip():
            errors += error(f"{prefix}: empty {field}")
    if row["track"] not in ALLOWED_TRACKS:
        errors += error(f"{prefix}: unsupported track {row['track']!r}")
    if row["training"] not in ALLOWED_TRAINING:
        errors += error(f"{prefix}: unsupported training value {row['training']!r}")
    searchable = " ".join((row["title"], row["scope"], row["backbone"])).casefold()
    if any(term in searchable for term in FORBIDDEN_LANGUAGE_MODEL_TERMS):
        errors += error(f"{prefix}: diffusion language models are out of scope")

if errors:
    raise SystemExit(1)
print(f"Validated {len(rows)} unique papers with complete author and revision metadata.")
