#!/usr/bin/env python3
"""Validate the skill's portable documentation and version consistency."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
text = (root / "SKILL.md").read_text(encoding="utf-8")
assert text.startswith("---\n"), "Missing YAML frontmatter"
front = text.split("---", 2)[1]
name = re.search(r"^name:\s*(\S+)", front, re.M)
assert name and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name.group(1))
assert root.name == name.group(1) or re.fullmatch(r"skill-[a-f0-9]+", root.name), "Unexpected skill directory"
desc = re.search(r"^description:\s*(.+)", front, re.M)
assert desc and 0 < len(desc.group(1)) <= 1024
assert re.search(r"^license:\s*Apache-2\.0\s*$", front, re.M)
version = re.search(r'^\s*version:\s*"([0-9]+\.[0-9]+\.[0-9]+)"', front, re.M)
assert version, "Missing skill version"
template = (root / "assets/course-template.md").read_text(encoding="utf-8")
assert re.search(r"^discovery_learning_version:\s*" + re.escape(version.group(1)) + r"$", template, re.M), "Course template version mismatch"

count = 0
for document in root.rglob("*.md"):
    content = document.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", content):
        if "://" in target or target.startswith("#"):
            continue
        path = (document.parent / target.split("#", 1)[0]).resolve()
        assert path.is_relative_to(root) and path.is_file(), f"Missing or external local reference: {document.name}: {target}"
        count += 1

for filename, prefix in (("acceptance-cases.md", "T"), ("platform-capabilities.md", "P")):
    content = (root / "tests" / filename).read_text(encoding="utf-8")
    ids = re.findall(r"^\| (" + prefix + r"\d+) \|", content, re.M)
    assert ids and len(ids) == len(set(ids)), f"Duplicate or missing test IDs: {filename}"
    assert not re.search(r"^\|.*\|\s*\n\s*\n\| " + prefix + r"\d+", content, re.M), f"Broken test table: {filename}"
    print(f"{filename}: {len(ids)} unique test designs")

print(f"Validated {count} local references and version {version.group(1)}")
