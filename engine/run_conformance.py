#!/usr/bin/env python3
"""Run the CARP v0.2.5 engine against the canonical conformance fixture pairs."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parent
    repo_root = root.parent
    parser = argparse.ArgumentParser(description="Run CARP canonical conformance checks.")
    parser.add_argument("--engine", type=Path, default=root / "engine.py")
    parser.add_argument("--expected", type=Path, default=repo_root / "conformance" / "tests" / "expected-outcomes.json")
    parser.add_argument("--fixtures", type=Path, default=repo_root / "conformance" / "fixtures")
    parser.add_argument("--schema-dir", type=Path, default=repo_root / "schemas")
    parser.add_argument("--write-outputs", action="store_true", help="Write observed JSON outputs next to this script under examples/conformance_outputs.")
    args = parser.parse_args()

    expected_path = args.expected
    fixtures_dir = args.fixtures
    schema_dir = args.schema_dir
    expected = json.loads(expected_path.read_text())

    output_dir = repo_root / "examples" / "conformance_outputs"
    if not expected.get("fixture_pairs"):
        parser.error("No canonical fixture pairs found.")
    if args.write_outputs:
        output_dir.mkdir(parents=True, exist_ok=True)

    failures = []
    for item in expected.get("fixture_pairs", []):
        a_name, b_name = item["pair"]
        expected_class = item["expected"]
        cmd = [
            sys.executable,
            str(args.engine),
            str(fixtures_dir / a_name),
            str(fixtures_dir / b_name),
            "--schema-dir",
            str(schema_dir),
        ]
        raw = subprocess.check_output(cmd, text=True)
        result = json.loads(raw)
        actual = result.get("result", {}).get("classification")
        label = f"{a_name} ↔ {b_name}"
        problems = []
        if actual != expected_class:
            problems.append(f"expected {expected_class}, got {actual}")
        if expected_class == "constraint_blocked":
            blocks = result.get("constraint_evaluation", {}).get("blocking_constraints", [])
            required_id = item.get("blocking_constraint_id")
            if not blocks or (required_id and not any(
                c.get("constraint_id") == required_id and c.get("status") == "hard_fail"
                for c in blocks
            )):
                problems.append(f"missing hard constraint block: {required_id or 'any'}")
            if result["result"].get("compatibility_score", "missing") is not None:
                problems.append("expected a null compatibility score")
            if result.get("metadata", {}).get("objects_scored", {}).get("pattern_comparisons") != 0:
                problems.append("patterns compared despite hard block")
        ok = not problems
        print(f"{label}: expected={expected_class} actual={actual} {'PASS' if ok else 'FAIL'}")
        if args.write_outputs:
            safe = label.replace(" ↔ ", "__").replace(".profile.json", "").replace(" ", "_")
            (output_dir / f"{safe}.json").write_text(json.dumps(result, indent=2))
        if not ok:
            failures.extend((label, problem) for problem in problems)

    if failures:
        print("\nFailures:")
        for label, problem in failures:
            print(f"- {label}: {problem}")
        return 1
    print(f"\nCanonical conformance suite passed ({len(expected['fixture_pairs'])} pairs).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
