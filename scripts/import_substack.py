"""Copy posts from Substack into the musings section of the website.

GitHub runs this once a day (see .github/workflows/import-substack.yml),
so you never need to run it yourself.

It reads the Substack address from the "substack:" line in _config.yml,
downloads the public feed of recent posts, and for every post:
  1. Cleans the text (removes sign-up boxes, scripts and Substack styling).
  2. Writes it to _posts/ with the "musings" tag, or updates the copy
     already there if the post was edited on Substack.

It never deletes anything. Posts that are gone from the feed stay here.

To try it with a saved feed file: python scripts/import_substack.py feed.xml
"""

import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "_posts"
CONFIG = ROOT / "_config.yml"

TIMEZONE = ZoneInfo("America/Los_Angeles")   # same as in _config.yml
CONTENT_TAG = "{http://purl.org/rss/1.0/modules/content/}encoded"

# Only these pieces of a Substack post are kept; other tags are dropped but
# their words stay.
KEEP_TAGS = {
    "p", "h1", "h2", "h3", "h4", "h5", "h6", "a", "strong", "b", "em", "i", "u", "s", "del",
    "sup", "sub", "br", "hr", "ul", "ol", "li", "blockquote", "pre", "code", "div", "span",
    "figure", "figcaption", "img", "table", "thead", "tbody", "tr", "th", "td", "iframe",
}
KEEP_ATTRS = {"href", "src", "alt", "title", "id", "width", "height", "start", "colspan", "rowspan"}
DROP_WITH_CONTENTS = {"script", "style", "form", "button", "svg", "noscript"}
NO_CLOSING_TAG = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
                  "param", "source", "track", "wbr"}
VIDEO_SITES = {"www.youtube.com", "www.youtube-nocookie.com", "player.vimeo.com", "open.spotify.com"}


class Cleaner(HTMLParser):
    """Rebuilds a post's HTML from the allowed tags only."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.words = []
        self.skipping = 0    # how many tags deep we are inside something dropped

    def handle_starttag(self, tag, attrs):
        attrs = {k: v or "" for k, v in attrs}
        if self.skipping:
            if tag not in NO_CLOSING_TAG:
                self.skipping += 1
            return
        if tag in DROP_WITH_CONTENTS or "subscription-widget" in attrs.get("class", ""):
            self.skipping = 1
            return
        if tag not in KEEP_TAGS:
            return
        if tag == "iframe":
            link = urlparse(attrs.get("src", ""))
            if link.scheme != "https" or link.netloc not in VIDEO_SITES:
                self.skipping = 1
                return
        kept = ""
        for name, value in attrs.items():
            if name not in KEEP_ATTRS:
                continue
            if name in {"href", "src"} and not re.match(r"(https?://|mailto:|#)", value.strip(), re.I):
                continue
            kept += f' {name}="{escape(value)}"'
        self.out.append(f"<{tag}{kept}>")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in NO_CLOSING_TAG:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in NO_CLOSING_TAG:
            return
        if self.skipping:
            self.skipping -= 1
        elif tag in KEEP_TAGS:
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        if not self.skipping:
            self.out.append(escape(data, quote=False))
            self.words.append(data)


def clean(html):
    """Return the cleaned HTML and the plain words of a post."""
    cleaner = Cleaner()
    cleaner.feed(html)
    cleaner.close()
    # Jekyll treats {{ and {% as instructions, so write { in its HTML form.
    body = "".join(cleaner.out).replace("{", "&#123;")
    return body, " ".join(" ".join(cleaner.words).split())


def substack_address():
    """Read the substack: line from _config.yml. Returns None if it is empty."""
    match = re.search(r"^substack:[ \t]*([^#\n]*)", CONFIG.read_text(encoding="utf-8"), re.M)
    address = match.group(1).strip().strip("\"'").rstrip("/") if match else ""
    if not address:
        return None
    return address if address.startswith("https://") else "https://" + address.removeprefix("http://")


def download(address):
    request = urllib.request.Request(address + "/feed", headers={"User-Agent": "Mozilla/5.0 (RSS reader)"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.read()
    except urllib.error.URLError as error:
        sys.exit(f"Could not read {address}/feed ({error}).\n"
                 "Check the substack: line in _config.yml. If the address is right, Substack may be\n"
                 "blocking GitHub; the website itself is fine and keeps the posts it already has.")


def imported_posts():
    """Find posts imported earlier: Substack id -> file."""
    found = {}
    for path in POSTS.glob("*.html"):
        match = re.search(r"^substack_id: (.+)$", path.read_text(encoding="utf-8"), re.M)
        if match:
            found[json.loads(match.group(1))] = path
    return found


def main():
    if len(sys.argv) > 1:
        feed = Path(sys.argv[1]).read_bytes()
    else:
        address = substack_address()
        if address is None:
            print("No Substack address yet (substack: in _config.yml is empty). Nothing to do.")
            return
        feed = download(address)

    try:
        items = ET.fromstring(feed).findall("./channel/item")
    except ET.ParseError as error:
        sys.exit(f"Substack sent something that is not a feed ({error}). Nothing was changed.")

    existing = imported_posts()
    changed = 0
    for item in items:
        link = (item.findtext("link") or "").strip()
        title = " ".join((item.findtext("title") or "untitled").split())
        published = item.findtext("pubDate")
        if not link.startswith("https://") or not published:
            print(f"Skipped (no link or date): {title}")
            continue
        post_id = (item.findtext("guid") or link).strip()
        date = parsedate_to_datetime(published).astimezone(TIMEZONE)
        slug = re.sub(r"[^a-z0-9]+", "-", urlparse(link).path.split("/")[-1].lower()).strip("-") or "post"

        body, words = clean(item.findtext(CONTENT_TAG) or item.findtext("description") or "")
        subtitle = clean(item.findtext("description") or "")[1]
        if not subtitle or subtitle == words:
            subtitle = " ".join(words.split()[:45])

        # An already imported post keeps its file, so its web address never changes.
        path = existing.get(post_id) or POSTS / f"{date:%Y-%m-%d}-musings-{slug}.html"
        # json.dumps puts safe quotes around text for the settings at the top of the post.
        text = "\n".join([
            "---",
            f"title: {json.dumps(title, ensure_ascii=False)}",
            f"date: {date:%Y-%m-%d %H:%M:%S %z}",
            "tags: [musings]",
            f"description: {json.dumps(escape(subtitle, quote=False), ensure_ascii=False)}",
            f"substack_url: {json.dumps(link)}",
            f"substack_id: {json.dumps(post_id)}",
            "---",
            body,
            "",
        ])
        if path.exists() and path.read_text(encoding="utf-8") == text:
            continue
        print(("Updated: " if path.exists() else "Added: ") + title)
        path.write_text(text, encoding="utf-8")
        changed += 1
    print(f"{len(items)} posts in the feed, {changed} added or updated.")


if __name__ == "__main__":
    main()
