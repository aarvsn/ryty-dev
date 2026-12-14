#!/usr/bin/env python3
"""Rewrite the live progress block in README.md from a progress snapshot.

The daily README progress workflow (.github/workflows/readme-progress.yml)
measures the tree with tools/progress.py, hands this script the resulting
progress.json and commits the refreshed block. The block lives between the
PROGRESS:START and PROGRESS:END markers; a run without markers seeds it
after the "Progress history" line of README.md.

Locally: python3 tools/update_readme_progress.py
(without --progress the script runs tools/progress.py into a temporary
directory first).

The script prints "changed" or "unchanged" as its last line so callers can
see whether the README moved.
"""

import argparse
import json
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

START_MARK = ("<!-- PROGRESS:START (this block is regenerated daily by "
              ".github/workflows/readme-progress.yml with "
              "tools/update_readme_progress.py; do not edit by hand) -->")
END_MARK = "<!-- PROGRESS:END -->"
HISTORY_ANCHOR = "[Progress history]"
PROGRESS_SITE = "https://aarvsn.github.io/Ryty/progress.html"
HISTORY_SITE = "https://aarvsn.github.io/Ryty/history.html"
BAR_WIDTH = 30
TABLE_BAR_WIDTH = 10
TOP_LIBRARIES = 15


def bar(done, total, width=BAR_WIDTH):
    """A filled/empty Unicode bar; empty when the total is zero."""
    filled = round(width * done / total) if total else 0
    return "\u2588" * filled + "\u2591" * (width - filled)


def percent_text(done, total):
    """The progress.py summary format: done/total (P.PP%)."""
    if not total:
        return "n/a"
    return f"{done}/{total} ({100 * done / total:.2f}%)"


def _forms_line(name, counts, width=BAR_WIDTH):
    if not counts:
        return None
    done, total = counts.get("decoded", 0), counts.get("total", 0)
    return f"{name:<14}{bar(done, total, width)}  {percent_text(done, total)}"


def render(data, updated_on):
    """The markdown block between the markers, from a progress.json object."""
    libraries = data["libraries"]
    shader_source = data.get("shader_source") or {}
    lines = [f"### Live progress - updated {updated_on}", "", "```text"]
    for line in (
        _forms_line("Libraries", {"decoded": libraries["done"],
                                  "total": libraries["total"]}),
        _forms_line("RDNA2 forms", shader_source.get("instructions")),
        _forms_line("gfx1013 forms",
                    (shader_source.get("profiles") or {})
                    .get("gfx1013", {}).get("instructions")),
    ):
        if line:
            lines.append(line)
    lines.append("```")
    lines.append("")

    groups = [g for g in libraries["groups"] if g["done"] + g["todo"] > 0]
    groups.sort(key=lambda g: (-(g["done"] + g["todo"]), g["name"]))
    lines += ["| Library | Implemented | Declared | Progress |",
              "| --- | ---: | ---: | --- |"]
    for group in groups[:TOP_LIBRARIES]:
        done, total = group["done"], group["done"] + group["todo"]
        gauge = f"`{bar(done, total, TABLE_BAR_WIDTH)} {100 * done / total:.2f}%`"
        lines.append(f"| [`{group['name']}`](core/libs/prx/{group['name']}) "
                     f"| {done} | {total} | {gauge} |")
    lines += ["", f"[Full progress page]({PROGRESS_SITE}) - "
                  f"[history]({HISTORY_SITE})"]
    return "\n".join(lines)


def update_readme(text, block):
    """Replace the marked block, or seed it after the history line.

    Returns the new text and whether anything moved.
    """
    start = text.find(START_MARK)
    if start != -1:
        end = text.find(END_MARK, start)
        if end == -1:
            raise SystemExit("README has PROGRESS:START but no PROGRESS:END")
        end += len(END_MARK)
        if text[start:end] == block:
            return text, False
        return text[:start] + block + text[end:], True

    anchor = text.find(HISTORY_ANCHOR)
    if anchor == -1:
        raise SystemExit("README has no PROGRESS markers and no "
                         f"{HISTORY_ANCHOR!r} line to seed the block after")
    line_end = text.find("\n", anchor)
    if line_end == -1:
        line_end = len(text)
    return text[:line_end + 1] + "\n" + block + "\n" + text[line_end + 1:], True


def measure():
    """Run tools/progress.py into a temporary directory, return its JSON."""
    with tempfile.TemporaryDirectory() as directory:
        subprocess.run([sys.executable, str(Path(__file__).parent /
                                            "progress.py"), directory],
                       check=True)
        return json.loads((Path(directory) / "progress.json").read_text(
            encoding="utf-8"))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--readme", type=Path, default=None,
                        help="the README to rewrite (default: README.md "
                             "next to this script's repository root)")
    parser.add_argument("--progress", type=Path, default=None,
                        help="a progress.json snapshot; measured fresh when "
                             "omitted")
    parser.add_argument("--date", default=None,
                        help="the updated-on date, YYYY-MM-DD (default: "
                             "today, UTC)")
    args = parser.parse_args(argv)

    root = Path(__file__).resolve().parents[1]
    readme = args.readme or root / "README.md"
    data = (json.loads(args.progress.read_text(encoding="utf-8"))
            if args.progress else measure())
    updated_on = args.date or datetime.now(timezone.utc).date().isoformat()

    block = f"{START_MARK}\n{render(data, updated_on)}\n{END_MARK}"
    text = readme.read_text(encoding="utf-8")
    updated, changed = update_readme(text, block)
    if changed:
        readme.write_text(updated, encoding="utf-8")
    print("changed" if changed else "unchanged")


if __name__ == "__main__":
    main()
