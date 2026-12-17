"""Check captured copy targets against a Framer Assets URL without opening links."""
import argparse
import sys
from urllib.parse import urlsplit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("asset", help="Exact value from Copy URL on the product")
    parser.add_argument("--target", action="append", required=True, metavar="LABEL=VALUE",
                        help="Captured field or clipboard value, repeat for each target")
    args = parser.parse_args()
    try:
        url = urlsplit(args.asset)
    except ValueError:
        parser.error("Cannot parse the asset URL")
    if (url.scheme != "https" or url.netloc not in ("framer.com", "www.framer.com")
            or not url.path.startswith("/m/") or not url.path[3:].strip("/")
            or any(c.isspace() for c in args.asset)):
        parser.error("Expected a Framer https://framer.com/m/ asset URL")
    seen = set()
    mismatches = []
    for entry in args.target:
        label, sep, value = entry.partition("=")
        label = label.strip()
        if not sep or not label or label in seen:
            parser.error("Use a unique label and an equals sign for each target")
        seen.add(label)
        if value != args.asset:
            mismatches.append(label)
    if mismatches:
        print("Check the captured URL for " + ", ".join(mismatches), file=sys.stderr)
        return 1
    print(f"All {len(seen)} supplied values match the asset URL exactly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
