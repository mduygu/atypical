#!/usr/bin/env python3
"""Draw one technique per engine from references/techniques.csv.

Techniques whose names already appear in the project log are skipped, so
repeated runs use different lenses. Prints JSON: {engine: {name, category, description}}.

Usage: python3 draw.py [--log PATH]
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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--log", default=".atypical/log.md")
    args = parser.parse_args()

    catalog = pathlib.Path(__file__).resolve().parent.parent / "references" / "techniques.csv"
    with catalog.open(newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["audience"] != "group"]

    log = pathlib.Path(args.log)
    used_text = log.read_text(encoding="utf-8") if log.exists() else ""

    picks = {}
    for engine, categories in ENGINE_CATEGORIES.items():
        pool = [r for r in rows if r["category"] in categories]
        fresh = [r for r in pool if r["technique_name"] not in used_text]
        choice = random.choice(fresh or pool)
        picks[engine] = {
            "name": choice["technique_name"],
            "category": choice["category"],
            "description": choice["description"],
        }
    print(json.dumps(picks, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
