import json
from pathlib import Path

try:
    from jsonschema import Draft202012Validator, FormatChecker, validators
except ImportError:
    raise SystemExit("Install dependency first: pip install jsonschema>=4.18.0")

try:
    from referencing import Registry, Resource
    from referencing.jsonschema import DRAFT202012
except ImportError:
    raise SystemExit("Install dependency first: pip install jsonschema>=4.18.0 (provides the referencing package)")

REPO_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = REPO_ROOT / "schemas"
fixture_dir = Path(__file__).resolve().parents[1] / "fixtures"

schema = json.loads((SCHEMA_DIR / "profile.schema.json").read_text())

# Build a registry so profile.schema.json's cross-file $refs (e.g. to
# agent-relationship.schema.json) resolve correctly, matching the approach in
# engine/engine.py's ProfileLoader._build_validator.
resources = []
for f in SCHEMA_DIR.glob("*.schema.json"):
    contents = json.loads(f.read_text())
    resource = Resource.from_contents(contents, default_specification=DRAFT202012)
    resources.append((f.name, resource))
    if contents.get("$id"):
        resources.append((contents["$id"], resource))
registry = Registry().with_resources(resources)

validator_cls = validators.validator_for(schema)
validator = validator_cls(schema, registry=registry, format_checker=FormatChecker())

failures = []
for path in sorted(fixture_dir.glob("*.profile.json")):
    instance = json.loads(path.read_text())
    errors = sorted(validator.iter_errors(instance), key=lambda e: list(e.path))
    if errors:
        failures.append((path.name, errors))
    else:
        print(f"PASS {path.name}")

if failures:
    print("\nValidation failures:")
    for name, errors in failures:
        print(f"\n{name}")
        for err in errors:
            loc = ".".join(str(p) for p in err.path) or "<root>"
            print(f"  - {loc}: {err.message}")
    raise SystemExit(1)

print("\nAll CARP v0.2 conformance fixtures passed schema validation.")
