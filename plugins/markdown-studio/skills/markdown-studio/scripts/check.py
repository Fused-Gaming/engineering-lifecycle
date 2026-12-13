#!/usr/bin/env python3
"""Offline structural checks only; reads one explicitly selected Markdown file."""
import argparse
import json
import re
from pathlib import Path

def check(text):
    issues = []
    fence = None
    previous = 0
    for n, line in enumerate(text.splitlines(), 1):
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if match:
            marker, tail = match.groups()
            if fence:
                if marker[0] == fence[0] and len(marker) >= len(fence) and not tail.strip():
                    fence = None
            else:
                fence = marker
            continue
        if fence:
            continue
        heading = re.match(r"^ {0,3}(#{1,6})\s+\S", line)
        if heading:
            level = len(heading.group(1))
            if previous and level > previous + 1:
                issues.append({"line": n, "code": "HEADING_SKIP"})
            previous = level
        if re.search(r"!\[\s*\]\(", line):
            issues.append({"line": n, "code": "EMPTY_IMAGE_ALT_REVIEW"})
    if fence:
        issues.append({"line": len(text.splitlines()), "code": "UNCLOSED_FENCE"})
    return issues

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    if not args.file.is_file() or args.file.stat().st_size > 2_000_000:
        parser.error("Expected a regular Markdown file no larger than 2 MB")
    try:
        issues = check(args.file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    print(json.dumps({"scope": "structural-only", "findings": issues}, indent=2))
    return int(bool(issues))

if __name__ == "__main__":
    raise SystemExit(main())
