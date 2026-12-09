"""Fail the build when a page points at an image the site does not ship.

GitBook rewrites pages when it syncs, and a renamed or re-uploaded screenshot can
leave a dangling reference behind. The site build copies `.gitbook/assets` into
the output, so every GitBook image path must resolve there.
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SITE = Path("site")
IMAGE_RE = re.compile(r"^.*?\.(png|jpe?g|gif|svg|webp)$", re.IGNORECASE)


class Images(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.sources: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag not in {"img", "source"}:
            return
        for name, value in attrs:
            if name in {"src", "srcset"} and value:
                self.sources.append(value)


def collect(page: Path) -> list[str]:
    parser = Images()
    parser.feed(page.read_text(encoding="utf-8", errors="ignore"))
    found = []
    for source in parser.sources:
        for part in source.split(","):
            candidate = part.strip().split(" ")[0]
            if candidate and IMAGE_RE.match(candidate.split("?")[0]):
                found.append(candidate)
    return found


def main() -> int:
    if not SITE.is_dir():
        print("site directory not built yet", file=sys.stderr)
        return 1

    missing: list[str] = []
    checked = 0
    for page in SITE.rglob("*.html"):
        for source in collect(page):
            if source.startswith(("http://", "https://", "//", "data:")):
                continue
            target = (page.parent / source.split("?")[0]).resolve()
            checked += 1
            if not target.is_file():
                missing.append(f"{page.relative_to(SITE)}: {source}")

    if missing:
        print("missing images:", len(missing), file=sys.stderr)
        for item in missing:
            print("  " + item, file=sys.stderr)
        return 1

    print(f"images checked: {checked}, all present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
