#!/usr/bin/env python3
"""Validate DISCOVERY.yaml schema, source fidelity and structural integrity."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    print("ERROR: PyYAML is required (pip install pyyaml)", file=sys.stderr)
    raise SystemExit(1)

from generate_discovery import DEFAULT_SCHEMA, build_projection, validate_schema


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--schema", type=Path, default=None)
    parser.add_argument("--strict", action="store_true", help="require exact source fidelity")
    args = parser.parse_args()

    root = args.catalog_root.resolve()
    schema_path = args.schema or root / DEFAULT_SCHEMA
    discovery_path = root / "DISCOVERY.yaml"
    try:
        actual = yaml.safe_load(discovery_path.read_text(encoding="utf-8"))
        if not isinstance(actual, dict):
            raise ValueError("DISCOVERY.yaml must contain a mapping")
        errors = validate_schema(actual, schema_path)
        if errors:
            for error in errors:
                print(f"SCHEMA ERROR: {error}", file=sys.stderr)
            return 1

        expected = build_projection(root)
        if actual != expected:
            print("ERROR: DISCOVERY.yaml does not faithfully match CATALOG.yaml and canonical records", file=sys.stderr)
            if args.strict:
                print("Run: python3 scripts/generate_discovery.py", file=sys.stderr)
            return 2

        ids = [entry["id"] for entry in actual["entries"]]
        if len(ids) != len(set(ids)):
            print("ERROR: duplicate Information Asset ids in DISCOVERY.yaml", file=sys.stderr)
            return 2

        print(
            f"OK: DISCOVERY.yaml schema and source fidelity validated "
            f"({actual['counts']['entries']} entries; {actual['counts']['relationships']} relationships)"
        )
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
