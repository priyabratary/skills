"""Compare a curated command inventory with Marketplace rows. No network or writes."""
import argparse
from collections import Counter
import json
from pathlib import Path


def check(commands, rows):
    if not isinstance(commands, list) or not commands or not all(
        isinstance(c, str) and c.strip() == c and c and not c.startswith("/")
        for c in commands
    ):
        raise ValueError("Supply a nonempty array of bare custom command names.")
    if len(set(commands)) != len(commands):
        raise ValueError("The command inventory contains duplicates.")
    if not isinstance(rows, list):
        raise ValueError("Supply an array of form rows.")
    seen = Counter()
    issues = []
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict) or not isinstance(row.get("name"), str):
            issues.append(f"Row {i} needs a name.")
            continue
        name = row["name"]
        seen[name] += 1
        text = row.get("description")
        if not isinstance(text, str) or not text.strip() or len(text) >= 100:
            issues.append(f"Row {i} ({name}) needs a description of 1–99 characters.")
    issues.extend(f"Duplicate {k}" for k, count in seen.items() if count > 1)
    issues.extend(f"Missing {k}" for k in commands if k not in seen)
    issues.extend(f"Unexpected {k!r}" for k in seen if k not in commands)
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("commands", type=Path)
    parser.add_argument("rows", type=Path)
    args = parser.parse_args()
    try:
        names = json.loads(args.commands.read_text(encoding="utf-8"))
        values = json.loads(args.rows.read_text(encoding="utf-8"))
        errors = check(names, values)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"{len(names)} unique skills. Longest description: "
          f"{max(len(row['description']) for row in values)} characters.")
