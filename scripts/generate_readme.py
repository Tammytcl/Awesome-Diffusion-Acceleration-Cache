#!/usr/bin/env python3
import csv
import urllib.parse
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "Paperlists.csv"
README = ROOT / "README.md"
VERIFIED_ON = "2026-07-23"
HICACHE_PLUS_PLUS = {
    "name": "HiCache++",
    "maintainer": "Krishi Attri",
    "version": "1.2.1",
    "release_date": "2026-07-02",
    "code_url": "https://github.com/Archerkattri/hicache-plus-plus",
    "package_url": "https://pypi.org/project/hicache-pp/",
    "archive_doi": "10.5281/zenodo.21122835",
    "preprint_doi": "10.31224/7309",
}


def split_tags(value):
    return [item.strip() for item in value.split(";") if item.strip()]


def link(label, url):
    return f"[{label}]({url})" if url else ""


def compact_authors(value, limit=6):
    authors = split_tags(value)
    shown = authors[:limit]
    suffix = " et al." if len(authors) > limit else ""
    return "; ".join(shown) + suffix


def badge(label, message, color):
    query = urllib.parse.urlencode({"label": label, "message": message, "color": color})
    return f"![{label}: {message}](https://img.shields.io/static/v1?{query})"


def taxonomy_badges(paper):
    badges = [badge("Method", paper["method"] or "Unnamed", "blue")]
    colors = {
        "Scope": "brightgreen",
        "Unit": "orange",
        "Reuse": "8a2be2",
        "Policy": "d4a017",
        "Training": "6c757d",
    }
    fields = [
        ("Scope", "scope"),
        ("Unit", "cache_unit"),
        ("Reuse", "reuse_mechanism"),
        ("Policy", "policy"),
        ("Training", "training"),
    ]
    for label, field in fields:
        for value in split_tags(paper[field]):
            if value != "unspecified":
                color = "success" if label == "Training" and value == "training-free" else colors[label]
                badges.append(badge(label, value, color))
    return " ".join(badges)


def resource_links(paper):
    resources = [link("Paper", paper["paper_url"]), link("Code", paper["code_url"])]
    if paper["doi"]:
        resources.append(link("DOI", f"https://doi.org/{paper['doi']}"))
    return " · ".join(item for item in resources if item)


with CATALOG.open(encoding="utf-8", newline="") as handle:
    papers = list(csv.DictReader(handle))

papers_ascending = sorted(papers, key=lambda paper: (paper["first_submitted"], paper["title"]))
number_by_id = {paper["arxiv_id"]: number for number, paper in enumerate(papers_ascending, 1)}
papers = list(reversed(papers_ascending))
years = sorted({paper["first_submitted"][:4] for paper in papers}, reverse=True)
by_year = defaultdict(list)
for paper in papers:
    by_year[paper["first_submitted"][:4]].append(paper)

scope_counts = Counter(tag for paper in papers for tag in split_tags(paper["scope"]))
track_counts = Counter(paper["track"] for paper in papers)
revised_count = sum(paper["last_revised"] != paper["first_submitted"] for paper in papers)
recent_count = sum(paper["first_submitted"][:4] in {"2025", "2026"} for paper in papers)

lines = [
    '<div align="center">',
    "",
    "# 🎨 Awesome Diffusion Acceleration Cache 🚀",
    "",
    "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
    badge("Papers", str(len(papers)), "ff69b4"),
    badge("Verified", VERIFIED_ON, "success"),
    badge("Metadata", "arXiv synced", "informational"),
    "",
    "**A verified and taxonomy-driven collection of cache, reuse, and forecasting methods for efficient generative diffusion and flow-matching inference.**",
    "",
    "*Titles, author order, submission dates, revision dates, categories, DOI, and journal references are synchronized from arXiv.*",
    "",
    "</div>",
    "",
    "## 🧭 Quick Navigation",
    "",
    "- [✨ At a Glance](#-at-a-glance)",
    "- [🔎 Curation and Date Policy](#-curation-and-date-policy)",
    "- [🧩 Taxonomy](#-taxonomy)",
    "- [🧰 Community Extension](#-community-extension)",
    "- [📝 Papers](#-papers)",
]
for year in years:
    lines.append(f"  - [{year}](#-{year})")
lines.extend([
    "- [🤝 Contributing](#-contributing)",
    "",
    "## ✨ At a Glance",
    "",
    '<div align="center">',
    "",
    badge("Total papers", str(len(papers)), "ff69b4"),
    badge("2025–2026", str(recent_count), "blueviolet"),
    badge("Revised papers", str(revised_count), "informational"),
    badge("Core methods", str(track_counts["core"]), "brightgreen"),
    badge("Systems", str(track_counts["systems"]), "orange"),
    badge("Adjacent", str(track_counts["adjacent"]), "yellow"),
    "",
    badge("Image", str(scope_counts["image"]), "2ea44f"),
    badge("Video", str(scope_counts["video"]), "1f6feb"),
    badge("3D / 4D", str(scope_counts["3D"]), "0ea5e9"),
    badge("World models", str(scope_counts["world model"]), "d73a49"),
    badge("WAM", str(scope_counts["WAM"]), "fb7185"),
    badge("Diffusion LLM", str(scope_counts["diffusion LLM"]), "8a2be2"),
    badge("Policy", str(scope_counts["policy"]), "f9c513"),
    "",
    "</div>",
    "",
    "## 🔎 Curation and Date Policy",
    "",
    "- **Core scope:** skip, reuse, forecast, compress, or share intermediate computation during iterative diffusion or flow-matching inference.",
    "- **Adjacent scope:** image/video/3D generation, world models, World Action Models (WAMs), diffusion policies, scientific diffusion, and diffusion language models are labeled explicitly.",
    "- **Authoritative metadata:** title, complete author order, first submission, latest revision, primary category, DOI, and journal reference come from the arXiv API.",
    "- **Date convention:** papers are grouped by their first arXiv submission date—not the arXiv identifier prefix, announcement month, or an unverified venue date.",
    "- **Anti-hallucination rule:** entries without a public primary source are excluded; uncertain taxonomy values remain `unspecified` instead of being guessed.",
    "- **Canonical data:** full author lists and metadata live in [`Paperlists.csv`](Paperlists.csv). Run `python scripts/sync_arxiv_metadata.py` before regenerating this page.",
    "",
    "## 🧩 Taxonomy",
    "",
    "The labels deliberately separate **what is cached**, **how it is reused**, and **when it is refreshed**.",
    "",
    "| Visual label | Axis | Examples |",
    "|---|---|---|",
    f"| {badge('Method', 'TeaCache', 'blue')} | Method name | TeaCache, ToCa, TaylorSeer |",
    f"| {badge('Scope', 'video', 'brightgreen')} | Task or modality | image, video, 3D, world model, WAM, policy, audio, diffusion LLM |",
    f"| {badge('Unit', 'feature', 'orange')} | Cached object | feature, block/layer, token, attention/KV, latent |",
    f"| {badge('Reuse', 'forecasting', '8a2be2')} | Reuse mechanism | direct reuse, delta reuse, forecasting, correction |",
    f"| {badge('Policy', 'adaptive', 'd4a017')} | Refresh policy | fixed, similarity-aware, error-aware, search-based |",
    f"| {badge('Training', 'training-free', 'success')} | Extra optimization | training-free, learned, system |",
    "",
    "## 🧰 Community Extension",
    "",
    "> This software extension is listed separately and is not included in the paper count.",
    "",
    f"- **{HICACHE_PLUS_PLUS['name']}** — A community-maintained extension of HiCache that adds a Dynamic Mode Decomposition / Prony exponential feature-forecast basis, PyPI packaging, and integrations for flow-matching 3D generators including Hunyuan3D, SAM 3D, and TRELLIS. The project's current benchmarks report a clear domain split: DMD is strongest on its tested flow-matching 3D generators, while polynomial Taylor/Hermite bases remain preferable on DiT-XL/2 ImageNet-256.",
    "",
    f"  *Maintainer: {HICACHE_PLUS_PLUS['maintainer']}*",
    "",
    f"  [GitHub]({HICACHE_PLUS_PLUS['code_url']}) · [PyPI]({HICACHE_PLUS_PLUS['package_url']}) · [Zenodo DOI](https://doi.org/{HICACHE_PLUS_PLUS['archive_doi']}) · [Preprint](https://doi.org/{HICACHE_PLUS_PLUS['preprint_doi']})",
    "",
    f"  {badge('Extends', 'HiCache', 'blue')} {badge('Version', HICACHE_PLUS_PLUS['version'], 'informational')} {badge('Basis', 'DMD / Prony', '8a2be2')} {badge('Scope', '3D generation', 'brightgreen')} {badge('License', 'MIT', '6c757d')}",
    "",
    f"  <sub>Release: {HICACHE_PLUS_PLUS['release_date']} · Software DOI: {HICACHE_PLUS_PLUS['archive_doi']}</sub>",
    "",
    "## 📝 Papers",
    "",
])

for year in years:
    open_attribute = " open" if year in {"2025", "2026"} else ""
    lines.extend([
        f"### 🗓 {year}",
        "",
        f"<details{open_attribute}>",
        f"<summary><b>{year} · {len(by_year[year])} papers</b></summary>",
        "",
    ])
    for paper in by_year[year]:
        number = number_by_id[paper["arxiv_id"]]
        revised = paper["last_revised"] if paper["last_revised"] != paper["first_submitted"] else "same as submission"
        lines.extend([
            f"- **[{number}] {paper['title']}**",
            "",
            f"  *{compact_authors(paper['authors'])}*",
            "",
            f"  {resource_links(paper)} · `submitted {paper['first_submitted']}` · `revised {revised}` · `{paper['primary_category']}`",
            "",
            f"  {taxonomy_badges(paper)}",
        ])
        if paper["journal_reference"]:
            lines.extend(["", f"  <sub>Published reference: {paper['journal_reference']}</sub>"])
        lines.append("")
    lines.extend(["</details>", ""])

lines.extend([
    "## 🤝 Contributing", "",
    "Please read [`CONTRIBUTING.md`](CONTRIBUTING.md). New entries need a public primary source and complete taxonomy fields.",
    "", "## 🙏 Acknowledgments", "",
    "Maintained by EPIC Lab at Shanghai Jiao Tong University. Corrections and contributions are welcome through issues and pull requests.", "",
])

README.write_text("\n".join(lines), encoding="utf-8")
