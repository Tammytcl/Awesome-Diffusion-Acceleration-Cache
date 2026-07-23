#!/usr/bin/env python3
import csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "Paperlists.csv"
README = ROOT / "README.md"


def split_tags(value):
    return [item.strip() for item in value.split(";") if item.strip()]


def link(label, url):
    return f"[{label}]({url})" if url else ""


def compact_authors(value, limit=4):
    authors = split_tags(value)
    shown = authors[:limit]
    suffix = " et al." if len(authors) > limit else ""
    return "; ".join(shown) + suffix


def escape(value):
    return value.replace("|", "\\|")


with CATALOG.open(encoding="utf-8", newline="") as handle:
    papers = list(csv.DictReader(handle))
papers.sort(key=lambda paper: (paper["first_submitted"], paper["title"]), reverse=True)
years = sorted({paper["first_submitted"][:4] for paper in papers}, reverse=True)
scope_counts = Counter(tag for paper in papers for tag in split_tags(paper["scope"]))
unit_counts = Counter(tag for paper in papers for tag in split_tags(paper["cache_unit"]))
revised_count = sum(paper["last_revised"] != paper["first_submitted"] for paper in papers)

lines = [
    '<div align="center">', "", "# Awesome Diffusion Acceleration Cache", "",
    "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
    f"![papers](https://img.shields.io/badge/papers-{len(papers)}-pink)",
    "![updated](https://img.shields.io/badge/updated-2026--07--23-brightgreen)", "",
    "A verified, taxonomy-driven catalog of cache and reuse methods for accelerating diffusion and flow-matching models.",
    "", "</div>", "", "## Scope and Curation Policy", "",
    "- **Core scope:** methods that skip, reuse, predict, compress, or share intermediate computation during iterative diffusion or flow-matching inference.",
    "- **Adjacent scope:** diffusion policies, speech/motion/3D generation, world models, and diffusion language models are retained but labeled explicitly.",
    "- **Authoritative metadata:** title, complete author order, first submission, latest revision, primary category, DOI, and journal reference are synchronized from the arXiv API.",
    "- **Date convention:** yearly sections use the first arXiv submission date, not the identifier prefix, announcement month, or an unverified venue date.",
    "- **No placeholder papers:** entries without a public primary source are not included; uncertain taxonomy values remain `unspecified` rather than guessed.",
    "- **Canonical data:** edit taxonomy/code fields in `Paperlists.csv`; synchronize bibliographic fields with `python scripts/sync_arxiv_metadata.py`.",
    "", "## Taxonomy", "",
    "Each paper is described on independent axes instead of a single ambiguous keyword:", "",
    "| Axis | Meaning | Typical values |", "|---|---|---|",
    "| `track` | Catalog role | core, systems, adjacent, survey/analysis |",
    "| `scope` | Task or modality | image, video, editing, policy, audio, motion/3D, world model, diffusion LLM |",
    "| `backbone` | Main denoiser/model family | U-Net, DiT, autoregressive diffusion, diffusion LLM, system |",
    "| `cache_unit` | Reused computational object | model output, latent, feature, block/layer, token, attention/KV, step, request |",
    "| `reuse_mechanism` | How a cached value is produced | direct reuse, delta reuse, interpolation, forecasting, calibration/correction, learned approximation |",
    "| `policy` | How refresh/reuse decisions are made | fixed, similarity, error-aware, magnitude/frequency-aware, budget/search, learned, system-aware |",
    "| `training` | Extra optimization requirement | training-free, learned, distillation-compatible, system |", "",
    "This taxonomy separates **what is cached**, **how it is reused**, and **when it is refreshed**—three concepts that were previously mixed together.",
    "", "## Snapshot", "", f"- **Total papers:** {len(papers)}",
    f"- **2025–2026 first submissions:** {sum(p['first_submitted'][:4] in {'2025', '2026'} for p in papers)}",
    f"- **Papers with later arXiv revisions:** {revised_count}",
    f"- **Scopes:** {', '.join(f'{key} ({value})' for key, value in scope_counts.most_common())}",
    f"- **Most common cache units:** {', '.join(f'{key} ({value})' for key, value in unit_counts.most_common(8))}",
    "", "## Papers", "",
]

by_year = defaultdict(list)
for paper in papers:
    by_year[paper["first_submitted"][:4]].append(paper)
for year in years:
    lines.extend([
        f"### {year}", "",
        "| Submitted / revised | Method, paper, and authors | Track / scope | Cache unit | Reuse / policy | Training |",
        "|---|---|---|---|---|---|",
    ])
    for paper in by_year[year]:
        resources = [link("paper", paper["paper_url"]), link("code", paper["code_url"])]
        if paper["doi"]:
            resources.append(link("DOI", f"https://doi.org/{paper['doi']}"))
        resources = " · ".join(item for item in resources if item)
        revision = paper["last_revised"] if paper["last_revised"] != paper["first_submitted"] else "same version"
        details = (
            f"**{escape(paper['method'] or '—')}** — {escape(paper['title'])}"
            f"<br>*{escape(compact_authors(paper['authors']))}*"
            f"<br>{resources} · `{paper['primary_category']}`"
        )
        if paper["journal_reference"]:
            details += f"<br>Journal ref: {escape(paper['journal_reference'])}"
        reuse = " / ".join(filter(None, [paper["reuse_mechanism"], paper["policy"]]))
        lines.append(
            f"| {paper['first_submitted']}<br>{revision} | {details} | "
            f"{paper['track']}<br>{paper['scope']} | {paper['cache_unit']} | {reuse} | {paper['training']} |"
        )
    lines.append("")
lines.extend([
    "## Contributing", "",
    "See [CONTRIBUTING.md](CONTRIBUTING.md). New entries must include a public primary source and all taxonomy fields.",
    "", "## Acknowledgments", "",
    "Maintained by EPIC Lab at Shanghai Jiao Tong University. Contributions and corrections are welcome through issues and pull requests.", "",
])
README.write_text("\n".join(lines), encoding="utf-8")
