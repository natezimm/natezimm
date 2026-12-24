#!/usr/bin/env python3
"""Checks the profile page as GitHub renders it: every link and image works, and images have alt text.

- Web addresses must answer with a success status, after redirects.
- Relative links must name a file in this repository.

Reading GitHub's HTML instead of the Markdown means every way of writing a
link is covered. It cannot see how the page looks: the verify skill does that.

Usage:
  gh api "repos/natezimm/natezimm/readme?ref=BRANCH" -H "Accept: application/vnd.github.html" > profile.html
  python3 scripts/check_links.py profile.html
  python3 scripts/check_links.py --self-test
"""

from __future__ import annotations

import http.client
import os
import sys
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser

ATTEMPTS = 3


class Page(HTMLParser):
    def __init__(self, html: str) -> None:
        super().__init__()
        self.targets: list[str] = []
        self.no_alt: list[str] = []
        self.feed(html)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "img":
            # GitHub serves images through its own proxy and keeps the original address here.
            target = values.get("data-canonical-src") or values.get("src")
            if not (values.get("alt") or "").strip():
                self.no_alt.append(target or "an image with no address")
        elif tag == "a":
            target = values.get("href")
        else:
            return
        if target and not target.startswith("#") and target not in self.targets:
            self.targets.append(target)


def web_problem(url: str) -> str | None:
    """Returns why the address does not work, or None. Retries, so one slow answer is not a failure."""
    problem = None
    for attempt in range(ATTEMPTS):
        if attempt:
            time.sleep(2 * attempt)
        try:
            ascii_url = urllib.parse.quote(url, safe="%/:?#[]@!$&'()*+,;=~")
            request = urllib.request.Request(ascii_url, headers={"User-Agent": "Mozilla/5.0 (link check)"})
            with urllib.request.urlopen(request, timeout=20):
                return None
        except (OSError, ValueError, http.client.HTTPException) as error:
            problem = str(error) or type(error).__name__
    return problem


def file_problem(target: str) -> str | None:
    path = urllib.parse.unquote(urllib.parse.urlsplit(target).path).lstrip("/")
    return None if os.path.exists(path or ".") else "no such file"


def check(html: str) -> int:
    page = Page(html)
    if not page.targets:
        print("no links found, so this is not the rendered profile")
        return 1
    failures = 0
    for target in page.targets:
        scheme = urllib.parse.urlsplit(target).scheme
        if scheme in ("http", "https"):
            problem = web_problem(target)
        elif scheme:
            continue
        else:
            problem = file_problem(target)
        failures += problem is not None
        print(f"{'FAIL' if problem else 'ok  '} {target}{f': {problem}' if problem else ''}")
    for image in page.no_alt:
        failures += 1
        print(f"FAIL no alt text: {image}")
    print(f"{failures} problem(s)" if failures else "links: ok")
    return 1 if failures else 0


def self_test() -> int:
    page = Page(
        '<a href="#top">x</a><a href="https://e.com/?a=1&amp;b=(2)">x</a><A HREF=README.md>x</A>'
        '<img src="https://proxy.example/1" data-canonical-src="https://e.com/i.svg" alt="Icons"><img src="b.png" alt="">'
    )
    cases = [
        (page.targets, ["https://e.com/?a=1&b=(2)", "README.md", "https://e.com/i.svg", "b.png"]),
        (page.no_alt, ["b.png"]),
        (file_problem("/README.md?plain=1#x"), None),
        (file_problem("no%20such.md"), "no such file"),
    ]
    failed = [case for case in cases if case[0] != case[1]]
    for actual, expected in failed:
        print(f"self-test: got {actual!r}, expected {expected!r}")
    print(f"self-test: {len(cases) - len(failed)} of {len(cases)} cases passed")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--self-test":
        sys.exit(self_test())
    with open(sys.argv[1], encoding="utf-8") as handle:
        sys.exit(check(handle.read()))
