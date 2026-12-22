#!/usr/bin/env python3
"""Check the built site: navigation, internal links, anchors and images.

Run it after `zensical build --clean --strict`. The strict build misses some broken links and
anchors, so this script reads the generated HTML and follows every internal reference.
"""

from __future__ import annotations

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SITE = ROOT / "site"


class ConfigLoader(yaml.SafeLoader):
    """Reads mkdocs.yml without running the Python names it mentions."""


ConfigLoader.add_multi_constructor("tag:yaml.org,2002:python/name:", lambda loader, suffix, node: suffix)


class Page(HTMLParser):
    """Collects the ids and the references of one page."""

    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.refs: list[str] = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if not value:
                continue
            if name == "id" or (tag == "a" and name == "name"):
                self.ids.add(value)
            elif name in ("href", "src"):
                self.refs.append(value)


def nav_pages(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, (list, dict)):
        for item in value.values() if isinstance(value, dict) else value:
            yield from nav_pages(item)


def check_nav(config) -> list[str]:
    listed = [page for page in nav_pages(config["nav"]) if page.endswith(".md")]
    existing = {str(path.relative_to(DOCS)) for path in DOCS.rglob("*.md")}
    problems = [f"Navigation points to a missing page: {page}" for page in listed if page not in existing]
    problems += [f"Page is not in the navigation: {page}" for page in sorted(existing - set(listed))]
    problems += [f"Page is listed twice: {page}" for page in sorted({p for p in listed if listed.count(p) > 1})]
    return problems


def check_links(config) -> tuple[list[str], int, int]:
    base = config["site_url"]
    prefix = urlsplit(base).path
    pages: dict[Path, Page] = {}
    for path in SITE.rglob("*.html"):
        pages[path] = Page()
        pages[path].feed(path.read_text(encoding="utf-8"))

    problems, checked = [], 0
    for path, page in sorted(pages.items()):
        if path.name == "404.html":
            continue
        folder = path.relative_to(SITE).parent.as_posix()
        url = base if folder == "." else f"{base}{folder}/"
        for ref in page.refs:
            target = urlsplit(urljoin(url, ref))
            if target.netloc != urlsplit(base).netloc or not target.path.startswith(prefix):
                continue
            checked += 1
            file = SITE / unquote(target.path[len(prefix):])
            if file.is_dir() or not file.suffix:
                file = file / "index.html"
            where = path.relative_to(SITE).parent
            if not file.exists():
                problems.append(f"{where}: broken link {ref}")
            elif target.fragment and file in pages and unquote(target.fragment) not in pages[file].ids:
                problems.append(f"{where}: unknown anchor {ref}")
    return sorted(set(problems)), len(pages), checked


def main() -> int:
    if not (SITE / "index.html").exists():
        print("Build the site first: zensical build --clean --strict")
        return 1
    config = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=ConfigLoader)
    problems = check_nav(config)
    broken, pages, checked = check_links(config)
    problems += broken
    for problem in problems:
        print(" -", problem)
    print(f"{'FAILED' if problems else 'PASSED'}: {pages} pages, {checked} internal references, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
