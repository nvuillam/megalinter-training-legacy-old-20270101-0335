"""Compute how long each pull request waited for its first review."""

import datetime
import json
import os
import sys

DEBUG = True


def load(path):
    """Read the exported pull requests."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def hours_between(a, b):
    """Return the number of hours from a to b."""
    return (b - a).total_seconds() / 3600


def compute(pulls):
    """Average the hours before the first review, per repository."""
    result = {}
    for p in pulls:
        if p["first_review"] is None:
            continue
        created = datetime.datetime.strptime(p["created"], "%Y-%m-%dT%H:%M:%SZ")
        reviewed = datetime.datetime.strptime(p["first_review"], "%Y-%m-%dT%H:%M:%SZ")
        repo = p["repo"]
        if repo not in result:
            result[repo] = []
        result[repo].append(hours_between(created, reviewed))
    averages = {}
    for repo, hours in result.items():
        averages[repo] = sum(hours) / len(hours)
    return averages


def export(averages, target):
    """Write the averages in the target folder."""
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "averages.json"), "w", encoding="utf-8") as out:
        out.write(json.dumps(averages))


def main():
    """Compute the averages of the file given as first argument."""
    try:
        pulls = load(sys.argv[1])
    except (IndexError, OSError, ValueError):
        print("cannot read pulls")
        return 1
    averages = compute(pulls)
    export(averages, sys.argv[2])
    if DEBUG:
        print(averages)
    return 0


if __name__ == "__main__":
    sys.exit(main())
