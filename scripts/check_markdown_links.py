#!/usr/bin/env python3
"""Check that relative links in repository Markdown files resolve locally."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def local_target(raw_target: str) -> str | None:
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        target = target[1 : target.index(">")]
    else:
        target = target.split(maxsplit=1)[0]

    lowered = target.lower()
    if not target or target.startswith("#"):
        return None
    if lowered.startswith(("http://", "https://", "mailto:")):
        return None

    target = target.split("#", 1)[0].split("?", 1)[0]
    return unquote(target) or None


def main() -> int:
    failures: list[str] = []

    for markdown_file in sorted(ROOT.rglob("*.md")):
        if ".git" in markdown_file.parts:
            continue

        text = markdown_file.read_text(encoding="utf-8")
        for line_number, line in enumerate(text.splitlines(), start=1):
            for match in LINK_PATTERN.finditer(line):
                target = local_target(match.group(1))
                if target is None:
                    continue

                resolved = (markdown_file.parent / target).resolve()
                if not resolved.is_relative_to(ROOT) or not resolved.exists():
                    failures.append(
                        f"{markdown_file.relative_to(ROOT)}:{line_number}: "
                        f"missing relative target {target!r}"
                    )

    if failures:
        print("Broken relative Markdown links:")
        print("\n".join(failures))
        return 1

    print("Relative Markdown links are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
