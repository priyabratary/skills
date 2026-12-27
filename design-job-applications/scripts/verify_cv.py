"""Verify live project name and domain link placement on a one-page CV, offline."""

import argparse
import sys
from urllib.parse import urlsplit

import pdfplumber


def check(page, urls):
    words = page.extract_words()
    problems = []
    last_top = -1
    for url in urls:
        parsed = urlsplit(url)
        if parsed.scheme != "https" or not parsed.hostname:
            problems.append(f"Expected an HTTPS project URL, got {url!r}")
            continue
        targets = [item for item in page.hyperlinks
                   if (item.get("uri") or "").rstrip("/") == url.rstrip("/")]
        hits = []
        for word in words:
            x = (word["x0"] + word["x1"]) / 2
            y = (word["top"] + word["bottom"]) / 2
            if any(item["x0"] <= x <= item["x1"] and item["top"] <= y <= item["bottom"]
                   for item in targets):
                hits.append(word)
        domains = [w for w in hits if parsed.hostname in w["text"].lower()]
        labels = [w for w in hits if w not in domains and any(c.isalpha() for c in w["text"])]
        if not domains or not labels:
            problems.append(f"{parsed.hostname} needs a linked title and a linked visible domain")
            continue
        top = min(w["top"] for w in domains)
        if top <= last_top:
            problems.append(f"{parsed.hostname} is out of order")
        last_top = top
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf")
    parser.add_argument("urls", nargs="+", help="Expected preview URLs, in reading order")
    args = parser.parse_args()
    with pdfplumber.open(args.pdf) as document:
        if len(document.pages) != 1:
            parser.error(f"Expected one page, found {len(document.pages)}")
        problems = check(document.pages[0], args.urls)
    if problems:
        print(*problems, sep="\n", file=sys.stderr)
        return 1
    print(f"Verified one page and {len(args.urls)} linked project titles and domains in order.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
