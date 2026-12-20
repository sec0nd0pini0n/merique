"""Stops empty documents and links to files that don't exist. Run from anywhere in the repository."""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
bad = []
for doc in sorted(root.rglob("*.md")):
    text = doc.read_text(encoding="utf-8")
    name = doc.relative_to(root)
    if len(text.split()) < 15:
        bad.append(f"{name}: almost empty")
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"[a-z]+:|#", link):
            continue
        if not (doc.parent / link.split("#")[0]).exists():
            bad.append(f"{name}: broken link {link}")
print("\n".join(bad) or "check_docs: fine")
sys.exit(bool(bad))
