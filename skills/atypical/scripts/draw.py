#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# ///
"""Draw one technique per engine from references/techniques.csv.

Techniques whose names already appear in the project log are skipped, so
repeated runs use different lenses. Techniques that only suit personal briefs
are skipped unless the brief is personal, and techniques that fit the brief
kind are preferred. Prints JSON: {engine: {name, category, description}}.

Usage: python3 draw.py [--log PATH|none] [--kind product|name|personal|technical|other]

Pass --log none to ignore the log, as headless runs do.
"""
import argparse
import csv
import json
import pathlib
import random

ENGINE_CATEGORIES = {
    "tail": ["wild", "absurdist", "quantum", "speculative_future"],
    "distant domain": ["biomimetic", "cultural", "creative"],
    "contradiction": ["constraint", "deep", "structured"],
    "persona": ["theatrical", "introspective_delight", "collaborative"],
}

KIND_FIT = {
    "product": {"feature", "novel"},
    "name": {"novel"},
    "personal": {"personal", "unstuck", "novel"},
    "technical": {"diagnosis", "strategy", "feature"},
    "other": set(),
}


def tags(row):
    return {t for t in row["good_for"].split("|") if t}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--log", default=".atypical/log.md")
    parser.add_argument("--kind", default="other")
    args = parser.parse_args()

    catalog = pathlib.Path(__file__).resolve().parent.parent / "references" / "techniques.csv"
    with catalog.open(newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["audience"] != "group"]

    if args.kind != "personal":
        rows = [r for r in rows if not tags(r) <= {"personal"}]

    used_text = ""
    if args.log and args.log.lower() != "none":
        log = pathlib.Path(args.log)
        if log.is_file():
            used_text = log.read_text(encoding="utf-8")
    fit = KIND_FIT.get(args.kind, set())

    picks = {}
    for engine, categories in ENGINE_CATEGORIES.items():
        pool = [r for r in rows if r["category"] in categories]
        fresh = [r for r in pool if r["technique_name"] not in used_text]
        fitting = [r for r in fresh if tags(r) & fit] if fit else []
        choice = random.choice(fitting or fresh or pool)
        picks[engine] = {
            "name": choice["technique_name"],
            "category": choice["category"],
            "description": choice["description"],
        }
    print(json.dumps(picks, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
