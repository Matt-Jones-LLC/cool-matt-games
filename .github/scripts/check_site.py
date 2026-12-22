#!/usr/bin/env python3
"""Check the site, locally and on every pull request. Standard library only.

    python3 .github/scripts/check_site.py [site-root]

What it checks:

- Every local link, script, stylesheet and image in every HTML page points at a file that exists.
  A link to a folder needs an index.html in that folder.
- Every #anchor points at an id that exists on the page it links to.
- Every page has a <title> and a meta description. 404.html is excused from the description:
  it is marked noindex and never appears in a search result.
- 404.html uses only root-relative addresses, because it is served for a missing page at any depth.
- Every sitemap.xml entry is on this site's domain and points at a page that exists.
- Every games/<name>/ folder has an index.html, a link from the home page, and a sitemap.xml entry.

Links to other websites are not fetched. The check makes no network request.
"""
import pathlib
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

SKIP_DIRS = {"dns", "node_modules", "_site"}
URL_ATTRS = {"href", "src", "poster"}


class Page(HTMLParser):
    """Collects what the checks need from one HTML file."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.urls = []          # (line, attribute, url)
        self.title = ""
        self.description = None
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        line = self.getpos()[0]
        attrs = {k: (v or "") for k, v in attrs}
        if tag == "title":
            self._in_title = True
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        if tag == "meta" and attrs.get("name", "").lower() == "description":
            self.description = attrs.get("content", "").strip()
        for attr in URL_ATTRS & attrs.keys():
            self.urls.append((line, attr, attrs[attr].strip()))
        # srcset is a comma-separated list of "address size" pairs.
        for candidate in attrs.get("srcset", "").split(","):
            if candidate.strip():
                self.urls.append((line, "srcset", candidate.split()[0]))

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def html_files(root):
    for path in sorted(root.rglob("*.html")):
        parts = path.relative_to(root).parts
        if not any(part.startswith(".") or part in SKIP_DIRS for part in parts[:-1]):
            yield path


def resolve(root, page, path):
    """The file a local address refers to, or None when it points outside the site."""
    base = root if path.startswith("/") else page.parent
    target = (base / unquote(path).lstrip("/")).resolve()
    if target != root and root not in target.parents:
        return None
    return target / "index.html" if path.endswith("/") or target.is_dir() else target


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parents[2]).resolve()
    errors = []
    pages = {}
    for path in html_files(root):
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        pages[path] = page

    for path, page in pages.items():
        name = path.relative_to(root).as_posix()
        if not page.title.strip():
            errors.append(f"{name}: no <title>")
        if not page.description and name != "404.html":
            errors.append(f"{name}: no meta description")

        for line, attr, url in page.urls:
            where = f"{name}:{line}"
            parts = urlsplit(url)
            if parts.scheme or parts.netloc:
                continue                      # another website, mailto:, data: and the like
            if not url:
                errors.append(f"{where}: empty {attr}")
                continue
            target = path
            if parts.path:
                if name == "404.html" and not parts.path.startswith("/"):
                    errors.append(f"{where}: {attr}=\"{url}\" is relative; 404.html is served at any "
                                  "depth, so it needs a root-relative address")
                    continue
                target = resolve(root, path, parts.path)
                if target is None or not target.is_file():
                    errors.append(f"{where}: {attr}=\"{url}\" points at a file that does not exist")
                    continue
            if parts.fragment and target in pages and unquote(parts.fragment) not in pages[target].ids:
                errors.append(f"{where}: {attr}=\"{url}\" points at an anchor that does not exist")

    # sitemap.xml: every entry is a real page on this site.
    cname = root / "CNAME"
    origin = f"https://{cname.read_text().strip()}" if cname.is_file() else None
    listed = set()
    sitemap = root / "sitemap.xml"
    if not sitemap.is_file():
        errors.append("sitemap.xml: missing")
    elif origin is None:
        errors.append("CNAME: missing, so sitemap.xml addresses cannot be checked")
    else:
        try:
            locs = [el.text.strip() for el in ET.parse(sitemap).iter() if el.tag.endswith("}loc") and el.text]
        except ET.ParseError as err:
            locs = []
            errors.append(f"sitemap.xml: not valid XML ({err})")
        for loc in locs:
            if loc != origin and not loc.startswith(origin + "/"):
                errors.append(f"sitemap.xml: {loc} is not on {origin}")
                continue
            target = resolve(root, sitemap, urlsplit(loc).path or "/")
            if target is None or not target.is_file():
                errors.append(f"sitemap.xml: {loc} points at a page that does not exist")
            else:
                listed.add(target)

    # Every game has a page, a card on the home page and a sitemap entry.
    home = root / "index.html"
    linked_from_home = set()
    if home in pages:
        for _, attr, url in pages[home].urls:
            parts = urlsplit(url)
            if attr == "href" and parts.path and not parts.scheme and not parts.netloc:
                linked_from_home.add(resolve(root, home, parts.path))
    else:
        errors.append("index.html: missing")
    games_dir = root / "games"
    games = sorted(d for d in games_dir.iterdir() if d.is_dir() and not d.name.startswith(".")) if games_dir.is_dir() else []
    for game in games:
        name = f"games/{game.name}/"
        index = game / "index.html"
        if not index.is_file():
            errors.append(f"{name}: no index.html")
            continue
        if index not in linked_from_home:
            errors.append(f"{name}: no card on index.html (nothing there links to /{name})")
        if origin and sitemap.is_file() and index not in listed:
            errors.append(f"{name}: no entry in sitemap.xml (expected {origin}/{name})")

    for line in errors:
        print("FAIL", line)
    print(f"checked {len(pages)} pages and {len(games)} games: {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
