"""Replay AF-010 with only the employer's location policy varied.

Run with python -m examples.location or python examples/location.py.
The browser demo carries a small snapshot of these results for offline use.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    # Direct execution puts examples/ on sys.path instead of the repository root.
    sys.path.insert(0, str(ROOT))

from engine.engine import CompatibilityEvaluator

FIXTURE = ROOT / "conformance" / "adversarial" / "AF-010-hidden-dealbreaker"
DEMO = ROOT / "demos" / "index.html"


def compare() -> dict:
    engine = CompatibilityEvaluator(ROOT / "schemas")
    candidate = engine.loader.load(FIXTURE / "profile_a.json")
    results = {}
    for policy in ("unspecified", "fully_remote", "on_site"):
        company = engine.loader.load(FIXTURE / "profile_b.json")
        # Keep the label neutral even when the original on-site rule changes.
        company.raw["entity"]["handle"] = "ExampleCompany"
        if policy == "unspecified":
            company.raw["constraints"] = []
        elif policy == "fully_remote":
            company.raw["constraints"][0].update(
                id="example-remote-role", text="Role is fully remote.", value=policy
            )
        engine.loader.validator.validate(company.raw)
        result = engine.evaluate(candidate, company)
        checks = result["constraint_evaluation"]
        entry = next(
            c
            for group in ("passed_constraints", "unknown_constraints", "blocking_constraints")
            for c in checks[group]
            if c["constraint_id"] == candidate.raw["constraints"][0]["id"]
        )
        results[policy] = {
            "classification": result["result"]["classification"],
            "constraint_status": checks["status"],
            "compatibility_score": result["result"]["compatibility_score"],
            "pattern_comparisons": result["metadata"]["objects_scored"]["pattern_comparisons"],
            "reason_code": entry["trace"][0]["reason_code"],
        }
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true", help="Verify the offline demo against the engine.")
    modes.add_argument("--refresh", action="store_true", help="Refresh the offline demo after review.")
    args = parser.parse_args()
    results = compare()
    print(json.dumps(results, indent=2))
    if args.check or args.refresh:
        html = DEMO.read_text(encoding="utf-8")
        match = re.search(r'<script id="results" type="application/json">(.*?)</script>', html, re.S)
        if not match:
            raise SystemExit("Missing demo snapshot")
        if args.check:
            if json.loads(match[1]) != results:
                raise SystemExit("Demo and engine disagree. Review before refreshing.")
        else:
            snapshot = json.dumps(results, indent=2).replace("<", r"\u003c")
            DEMO.write_text(html[:match.start(1)] + "\n" + snapshot + "\n" + html[match.end(1):], encoding="utf-8")


if __name__ == "__main__":
    main()
