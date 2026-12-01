#!/usr/bin/env python3
"""Render README.md and entries/*.md from data/entries.yaml.

Usage:
    pip install pyyaml
    python scripts/build.py                 # oldest -> newest (default)
    python scripts/build.py --newest-first  # newest -> oldest
"""
import argparse
import re
from collections import OrderedDict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KIND = {"paper": "📄 Paper", "tool": "🧰 Tool", "blog": "📰 Post", "repo": "💻 Repo", "talk": "🎤 Talk"}
STATUS = {
    "peer-reviewed": "✅ peer-reviewed",
    "preprint": "🧪 preprint",
    "product": "🏷️ product",
    "blog": "📰 blog / talk",
    "code": "💻 open-source",
}
DEPTH = {"read": "", "seen": " 🔍"}


def parse_date(s):
    """Return (sortable tuple, year). Supports dd/mm/yyyy, mm/yyyy, yyyy."""
    s = str(s).strip()
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", s)
    if m:
        d, mo, y = map(int, m.groups())
        return (y, mo, d), y
    m = re.fullmatch(r"(\d{2})/(\d{4})", s)
    if m:
        mo, y = map(int, m.groups())
        return (y, mo, 0), y
    m = re.fullmatch(r"(\d{4})", s)
    if m:
        y = int(m.group(1))
        return (y, 0, 0), y
    return (9999, 0, 0), 9999


def link_row(links):
    parts = []
    for key, icon, label in (("paper", "📄", "paper"), ("project", "🌐", "site"), ("code", "💻", "code"), ("other", "🔗", "link")):
        if links.get(key):
            parts.append(f"[{icon} {label}]({links[key]})")
    return " · ".join(parts)


def entry_page(e):
    lines = [
        f"# {e['name']}",
        "",
        f"> **{KIND.get(e['kind'], e['kind'])}** · {STATUS.get(e['status'], e['status'])} · **{e['date']}**",
        "",
        f"| | |",
        f"|---|---|",
        f"| **Venue** | {e['venue']} |",
        f"| **Authors / org** | {e['authors']} |",
        f"| **Input** | {e['input']} |",
        f"| **Output** | {e['output']} |",
        "",
        "## What it does",
        e["summary"],
        "",
        "## Why it matters for SceneWeaver",
        e["relevance"],
        "",
        "## Links",
        link_row(e.get("links", {})) or "_none_",
        "",
        "---",
        f"<sub>Date note: {e['date_note']}" + (" · Only seen in search so far, not yet reviewed in depth." if e.get("depth") == "seen" else "") + "</sub>",
        "",
        "[← Back to timeline](../README.md)",
        "",
    ]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--newest-first", action="store_true")
    args = ap.parse_args()

    data = yaml.safe_load((ROOT / "data" / "entries.yaml").read_text(encoding="utf-8"))
    entries = data["entries"]
    backlog = data.get("backlog", [])

    dated = [e for e in entries if not e.get("undated")]
    undated = [e for e in entries if e.get("undated")]
    dated.sort(key=lambda e: parse_date(e["date"])[0], reverse=args.newest_first)

    # per-entry pages
    out_dir = ROOT / "entries"
    out_dir.mkdir(exist_ok=True)
    for old in out_dir.glob("*.md"):
        old.unlink()
    for e in entries:
        (out_dir / f"{e['id']}.md").write_text(entry_page(e), encoding="utf-8")

    def row(e, show_date=True):
        name = f"**[{e['name']}](entries/{e['id']}.md)**{DEPTH.get(e.get('depth'), '')}"
        io = f"{e['input']} → {e['output']}"
        date = e["date"] if show_date else e["date"]
        return f"| `{date}` | {name}<br><sub>{e['venue']}</sub> | {io} | {link_row(e.get('links', {}))} |"

    header = "| Date | Name | Input → Output | Links |\n|:--|:--|:--|:--|"

    # group by year
    groups = OrderedDict()
    for e in dated:
        groups.setdefault(parse_date(e["date"])[1], []).append(e)

    timeline = []
    for year, items in groups.items():
        timeline += [f"### {year}", "", header] + [row(e) for e in items] + [""]

    unconfirmed = ["### Date to confirm", "", "Creation or release dates for these were not verified. Fill them in `data/entries.yaml` when you have them.", "", header]
    unconfirmed += [row(e) for e in undated] + [""]

    backlog_md = ["| Name | Where it came from | Link |", "|:--|:--|:--|"]
    backlog_md += [f"| {b['name']} | {b['where']} | [open]({b['link']}) |" for b in backlog]

    n_total = len(entries)
    n_papers = sum(1 for e in entries if e["kind"] == "paper")
    n_code = sum(1 for e in entries if e.get("links", {}).get("code"))
    order = "newest first" if args.newest_first else "oldest → newest"

    readme = f"""<div align="center">

<img src="assets/banner.svg" alt="Scene Atlas" width="100%"/>

**A living, chronological map of tools and research that turn images, scans and prompts into editable 3D scenes for robot simulation.**

![entries](https://img.shields.io/badge/entries-{n_total}-0b7285?style=flat-square)
![papers](https://img.shields.io/badge/papers-{n_papers}-1c7ed6?style=flat-square)
![with code](https://img.shields.io/badge/with%20code-{n_code}-2b8a3e?style=flat-square)
![focus](https://img.shields.io/badge/focus-Isaac%20Sim%20%7C%20OpenUSD%20%7C%20Blender-495057?style=flat-square)

</div>

---

## Why this exists

I am building **SceneWeaver**, an AI-assisted, human-in-the-loop way to author 3D indoor environments for robotics simulation. This repository is my reading list and reference map: what exists, when it appeared, what it takes as input, what it produces, and where to find the paper, the project page and the code.

> **How to read it.** Each row is one tool or paper, listed **{order}**. Click a name for a short page with the summary and why it matters to SceneWeaver. 🔍 means *seen but not yet reviewed in depth*.

| Symbol | Meaning |
|:--|:--|
| 📄 / 🌐 / 💻 / 🔗 | paper / project page / code / other link |
| ✅ | peer-reviewed venue |
| 🧪 | preprint (arXiv) |
| 🏷️ | commercial product |
| 🔍 | seen in a search or inside another page, not yet reviewed |

## The landscape in one picture

```mermaid
flowchart LR
    A[Text prompt] --> S[Scene synthesis<br/>SceneCraft, Holodeck, SceneSmith, SAGE]
    B[Single image] --> R[Image to editable scene<br/>VIGA, SEIG, SceneRig, FIRE3D, ACDC]
    C[Video / photos] --> P[Capture and reconstruction<br/>NuRec, Atlas, Insta360, Splatica]
    D[LiDAR / RGB-D scan] --> L[Scan to structure<br/>RoomPlan, roomform, LiteReality, Hydra]
    S --> U[(Editable scene<br/>JSON / Blender / USD)]
    R --> U
    L --> U
    P --> G[(Splat / mesh)]
    U --> I[Isaac Sim]
    G --> I
```

## Timeline ({order})

{chr(10).join(timeline)}
{chr(10).join(unconfirmed)}
## Reading backlog

Seen inside other pages but not yet reviewed.

{chr(10).join(backlog_md)}

## Add or update an entry

1. Edit `data/entries.yaml` (copy any existing block).
2. Run `pip install pyyaml` once, then `python scripts/build.py`.
3. Commit the regenerated `README.md` and `entries/`.

To fill exact arXiv dates automatically, run `python scripts/arxiv_dates.py` (it prints the submission date for every arXiv link in the file).

## Notes on accuracy

- Dates are **dd/mm/yyyy** when the exact day was verified, otherwise **mm/yyyy** or **yyyy** with the reason in each entry's date note.
- Summaries come from abstracts, project pages and READMEs, not full reading of every paper. Treat 🔍 items as leads.
- Many 2026 entries are arXiv preprints that have not been peer reviewed.

<div align="center"><sub>Maintained by <a href="https://github.com/khanshahid2022">@khanshahid2022</a> · University of Manchester · built for revisiting, not for hype.</sub></div>
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"Wrote README.md and {len(entries)} entry pages ({order}).")


if __name__ == "__main__":
    main()
