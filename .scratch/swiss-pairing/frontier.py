#!/usr/bin/env python3
"""List the wayfinder frontier for the Swiss pairing map.

Frontier = tickets with Status: open whose every blocker is Status: resolved.
Run from anywhere:  python3 .scratch/swiss-pairing/frontier.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
ISSUES = ROOT / "issues"


def field(text, name):
    m = re.search(rf"^{name}:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


tickets = {}
for f in sorted(ISSUES.glob("*.md")):
    text = f.read_text()
    num = f.name.split("-")[0]
    tickets[num] = {
        "file": f,
        "title": text.splitlines()[0].lstrip("# ").strip(),
        "type": field(text, "Type"),
        "status": field(text, "Status"),
        "blockers": re.findall(r"\d+", field(text, "Blocked by")),
    }


def status_of(num):
    return tickets.get(num, {}).get("status", "missing")


frontier, blocked = [], []
for num, t in tickets.items():
    if t["status"] != "open":
        continue
    open_blockers = [b for b in t["blockers"] if status_of(b) != "resolved"]
    (blocked if open_blockers else frontier).append((num, t, open_blockers))

print("FRONTIER (takeable now):")
for num, t, _ in frontier:
    print(f"  [{t['type']}] {t['title']}\n      {t['file'].relative_to(ROOT.parent.parent)}")
if not frontier:
    print("  (none: ask how to turn 'Not yet specified' into tickets)")

print("\nBLOCKED:")
for num, t, open_blockers in blocked:
    names = ", ".join(tickets[b]["title"] for b in open_blockers)
    print(f"  {t['title']}  (waiting on: {names})")

print("\nRESOLVED:")
for num, t in tickets.items():
    if t["status"] == "resolved":
        print(f"  {t['title']}")
