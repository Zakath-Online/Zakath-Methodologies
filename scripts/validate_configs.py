"""Validate every methodology config in this repository against the JSON Schema.

Usage: python scripts/validate_configs.py
Exits non-zero if any config is invalid.
"""

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "schema" / "methodology-config.schema.json"
CONFIGS = [ROOT / "templates" / "methodology-config.example.json", *sorted((ROOT / "methodologies").glob("*/config.json"))]


def main() -> int:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    failures = 0
    for path in CONFIGS:
        config = json.loads(path.read_text(encoding="utf-8"))
        errors = sorted(validator.iter_errors(config), key=lambda e: list(e.absolute_path))
        rel = path.relative_to(ROOT).as_posix()
        if errors:
            failures += 1
            for error in errors:
                where = "/".join(str(p) for p in error.absolute_path) or "(root)"
                print(f"FAIL {rel}: {where}: {error.message}")
        else:
            print(f"ok   {rel}")
        # Published methodologies must not keep the template placeholders.
        if path.parent.name != "templates" and (config.get("id", "").endswith("XXXX") or config.get("rate") == ""):
            failures += 1
            print(f"FAIL {rel}: placeholder id or empty rate in a published methodology")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
