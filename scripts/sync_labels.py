"""Preview or upsert the versioned label manifest on one explicitly selected GitHub repository."""
import argparse
import json
from pathlib import Path
import re
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", help="Explicit GitHub OWNER/REPO")
    parser.add_argument("--apply", action="store_true", help="Create/update matching labels; never delete")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repository):
        parser.error("Use an explicit OWNER/REPO")
    path = Path(__file__).resolve().parents[1] / ".github" / "labels.json"
    labels = json.loads(path.read_text(encoding="utf-8"))
    print(f"Target: {args.repository} ({'apply' if args.apply else 'preview only'})", flush=True)
    for label in labels:
        print(f"  upsert {label['name']} #{label['color']}", flush=True)
    if not args.apply:
        return
    actual = subprocess.check_output(
        ["gh", "repo", "view", args.repository, "--json", "nameWithOwner", "--jq", ".nameWithOwner"],
        text=True,
    ).strip()
    if actual.casefold() != args.repository.casefold():
        raise SystemExit(f"Repository mismatch: {actual}")
    for label in labels:
        subprocess.run(
            ["gh", "label", "create", label["name"], "--repo", actual,
             "--color", label["color"], "--description", label["description"], "--force"],
            check=True,
        )


if __name__ == "__main__":
    main()
