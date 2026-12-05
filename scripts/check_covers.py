#!/usr/bin/env python3
"""Check that each dated translation has a valid, indexed cover image."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
COVERS = ROOT / "covers"
INDEX = ROOT / "index.html"
ISSUE_RE = re.compile(r"^经济学人 (\d{4}-\d{2}-\d{2}) 全文译本\.html$")

issues = {m.group(1): p for p in ROOT.iterdir() if p.is_file() and (m := ISSUE_RE.match(p.name))}
cover_files = {p.stem: p for p in COVERS.glob("*.jpg")} if COVERS.exists() else {}
index = INDEX.read_text(encoding="utf-8") if INDEX.exists() else ""
errors = []

for date, issue in sorted(issues.items()):
    cover = cover_files.get(date)
    if cover is None:
        errors.append(f"MISSING cover: covers/{date}.jpg (for {issue.name})")
        continue
    if not cover.read_bytes().startswith(bytes.fromhex("ffd8ff")):
        errors.append(f"INVALID JPEG: {cover.relative_to(ROOT)}")
    if f"./covers/{date}.jpg" not in index:
        errors.append(f"NOT IN HOMEPAGE: ./covers/{date}.jpg")
    if issue.name not in index and issue.name.replace(" ", "%20") not in index:
        # Link text may URL-encode spaces and Chinese characters differently; date must be present.
        if date not in index:
            errors.append(f"ISSUE NOT IN HOMEPAGE: {issue.name}")

for date, cover in sorted(cover_files.items()):
    if date not in issues:
        errors.append(f"ORPHAN cover: {cover.relative_to(ROOT)} (no matching issue HTML)")

if errors:
    print("Cover check failed:")
    print("\n".join(f"- {e}" for e in errors))
    sys.exit(1)

print(f"Cover check passed: {len(issues)} issues, {len(cover_files)} JPEG covers; all are indexed and matched.")
