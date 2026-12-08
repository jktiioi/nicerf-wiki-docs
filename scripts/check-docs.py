#!/usr/bin/env python3
"""Validate Markdown documentation files in the public docs repository."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MEDIA = ROOT / "media"

errors: list[str] = []

if not DOCS.is_dir():
    raise SystemExit("Missing docs/ directory.")

md_files = sorted(DOCS.rglob("*.md"))
if not md_files:
    errors.append("No Markdown files found under docs/.")

for path in md_files:
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")

    # 1. Must start with YAML frontmatter containing non-empty title
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", text, re.S)
    if not m:
        errors.append(f"{rel}: missing YAML frontmatter block (--- ... ---).")
        continue
    fm, body = m.group(1), m.group(2)
    title_match = re.search(r"^title:\s*(.+?)\s*$", fm, re.M)
    if not title_match or not title_match.group(1).strip("\"' "):
        errors.append(f"{rel}: missing non-empty `title` in frontmatter.")

    # 2. Must have non-empty body
    if not body.strip():
        errors.append(f"{rel}: document body is empty.")

    # 3. Disallow raw script/iframe injection
    if re.search(r"<\s*(script|iframe|object|embed)\b", body, re.I):
        errors.append(f"{rel}: contains disallowed HTML tag (<script>/<iframe>/<object>/<embed>).")

    # 4. Verify local /wiki/media/ image references exist in media/
    for ref in re.findall(r"/wiki/media/([^)\"'\s>]+)", body):
        media_file = MEDIA / ref
        if not media_file.is_file():
            errors.append(f"{rel}: referenced media file not found: media/{ref}")

    # 5. Disallow broken generated-file headers inside public docs
    if "<!-- Generated" in text:
        errors.append(f"{rel}: generated file marker should not be committed in public docs.")

if errors:
    print(f"FAILED: {len(errors)} issue(s)")
    for err in errors:
        print("-", err)
    sys.exit(1)

print(f"Passed: validated {len(md_files)} public Markdown doc(s).")
