"""Rebuild the GitHub menu from Markdown. Requires Python 3.9+."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
readme = root / "README.md"
old = readme.read_text()
start, end = "<!-- menu -->", "<!-- /menu -->"
before, rest = old.split(start)
_, after = rest.split(end)
rows = {}
for file in sorted((root / "recipes").glob("*.md")):
    if file.name == "_template.md":
        continue
    text = file.read_text()
    title = text.splitlines()[0].removeprefix("# ").strip() if text else ""
    if (not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", file.stem)
            or not text.startswith("# ") or not title or title.casefold() in rows
            or any(c in title for c in "[]<>") or "…" in text
            or not re.search(r"^## Ingredients\n\s*- \S", text, re.M)
            or not re.search(r"^## Method\n\s*1\. \S", text, re.M)):
        sys.exit(f"Check filename, title, ingredients, method or placeholders in {file}")
    pics = re.findall(r"!\[[^]]*\]\(([^)]+)\)", text)
    for pic in pics:
        if not re.fullmatch(r"photos/[a-z0-9-]+\.jpg", pic) or not (file.parent / pic).is_file():
            sys.exit(f"Check local photo {pic} in {file}")
    rows[title.casefold()] = f"- [{title}]({file.relative_to(root)})"
menu = "\n".join(rows[key] for key in sorted(rows)) or (
    "[Garlic toast](examples/garlic-toast.md) · Example recipe")
new = f"{before}{start}\n{menu}\n{end}{after}"
if "--check" in sys.argv:
    if old != new:
        sys.exit("Rebuild the menu with python3 tools/menu.py")
else:
    readme.write_text(new)
