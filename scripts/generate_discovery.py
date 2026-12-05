#!/usr/bin/env python3
"""Generate the Information Asset discovery projection (CR-IA-CAT-37).

DISCOVERY.yaml is derived navigation data. Canonical entity YAML remains
authoritative and CATALOG.yaml remains the structural inventory.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    print("ERROR: PyYAML is required (pip install pyyaml)", file=sys.stderr)
    raise SystemExit(1)

DEFAULT_SCHEMA = "schemas/discovery-index.schema.json"
RELATIONSHIP_FIELDS = (
    "id", "source_id", "target_id", "relationship_type", "direction"
)
GROUNDING_FAMILIES = {"process", "capability", "metric", "ungrounded"}


def load_yaml(path: Path) -> dict[str, Any]:
    try:
        with path.open("r", encoding="utf-8") as handle:
            payload = yaml.safe_load(handle)
    except (OSError, yaml.YAMLError) as exc:
        raise ValueError(f"{path}: unable to read valid YAML: {exc}") from exc
    if not isinstance(payload, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return payload


def _facet(counter: Counter[str]) -> list[dict[str, Any]]:
    return [{"value": value, "count": counter[value]} for value in sorted(counter)]


def build_projection(root: Path) -> dict[str, Any]:
    catalog_path = root / "CATALOG.yaml"
    catalog_payload = load_yaml(catalog_path)
    catalog = catalog_payload.get("catalog")
    if not isinstance(catalog, dict):
        raise ValueError("CATALOG.yaml: missing catalog mapping")
    entities = catalog.get("entities")
    if not isinstance(entities, list):
        raise ValueError("CATALOG.yaml: catalog.entities must be a list")

    entries: list[dict[str, Any]] = []
    counters: dict[str, Counter[str]] = {
        key: Counter() for key in (
            "consumption_form", "lifecycle_status", "state",
            "grounding_family", "tags", "relationship_type"
        )
    }
    relationship_count = 0
    seen_ids: set[str] = set()

    for inventory in entities:
        if not isinstance(inventory, dict):
            raise ValueError("CATALOG.yaml: entity entry must be a mapping")
        canonical_count = inventory.get("canonical_count", 0)
        retired_count = inventory.get("retired_count", 0)
        state = inventory.get("state")
        if (canonical_count <= 0 and retired_count <= 0) or state not in {"canonical", "retired"}:
            continue

        entity_id = inventory.get("id")
        relative_path = inventory.get("path")
        if not isinstance(entity_id, str) or not isinstance(relative_path, str):
            raise ValueError(f"CATALOG.yaml: canonical entry missing id/path: {inventory!r}")
        if entity_id in seen_ids:
            raise ValueError(f"CATALOG.yaml: duplicate canonical id {entity_id}")
        seen_ids.add(entity_id)

        record_path = root / relative_path
        if not record_path.is_file():
            raise ValueError(f"{entity_id}: canonical record path does not resolve: {relative_path}")
        record = load_yaml(record_path)
        if record.get("id") != entity_id:
            raise ValueError(f"{entity_id}: canonical YAML id mismatch at {relative_path}")
        if record.get("type") != inventory.get("type"):
            raise ValueError(f"{entity_id}: canonical type differs from CATALOG.yaml")
        for field in ("version", "lifecycle_status"):
            if record.get(field) != inventory.get(field):
                raise ValueError(f"{entity_id}: canonical {field} differs from CATALOG.yaml")

        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"{entity_id}: canonical name must be a non-empty string")

        path_parts = Path(relative_path).parts
        if len(path_parts) < 3 or path_parts[0:2] != ("entities", "v1-alpha"):
            raise ValueError(f"{entity_id}: unexpected canonical path {relative_path}")
        grounding_family = path_parts[2]
        if grounding_family not in GROUNDING_FAMILIES:
            raise ValueError(f"{entity_id}: unsupported grounding family {grounding_family!r}")

        tags = record.get("tags", [])
        if tags is None:
            tags = []
        if not isinstance(tags, list) or any(not isinstance(tag, str) for tag in tags):
            raise ValueError(f"{entity_id}: tags must be a list of strings")

        evidence = record.get("evidence") or {}
        sources = evidence.get("sources", []) if isinstance(evidence, dict) else []
        if not isinstance(sources, list):
            raise ValueError(f"{entity_id}: evidence.sources must be a list")
        source_kinds: set[str] = set()
        for source in sources:
            if not isinstance(source, dict) or not isinstance(source.get("kind"), str):
                raise ValueError(f"{entity_id}: evidence source must declare a kind")
            source_kinds.add(source["kind"])

        provenance = record.get("provenance") or {}
        passage = provenance.get("ladder_passage", []) if isinstance(provenance, dict) else []
        if not isinstance(passage, list):
            raise ValueError(f"{entity_id}: provenance.ladder_passage must be a list")
        admission_stage = None
        if passage:
            latest = passage[-1]
            if not isinstance(latest, dict) or not isinstance(latest.get("stage"), str):
                raise ValueError(f"{entity_id}: latest admission passage must declare a stage")
            admission_stage = latest["stage"]

        relationships = record.get("relationships", []) or []
        if not isinstance(relationships, list):
            raise ValueError(f"{entity_id}: relationships must be a list")
        projected_relationships: list[dict[str, Any]] = []
        for relationship in relationships:
            if not isinstance(relationship, dict):
                raise ValueError(f"{entity_id}: relationship entry must be a mapping")
            missing = [key for key in ("source_id", "target_id", "relationship_type")
                       if key not in relationship]
            if missing:
                raise ValueError(f"{entity_id}: relationship missing {', '.join(missing)}")
            projected = {
                key: relationship[key]
                for key in RELATIONSHIP_FIELDS
                if key in relationship
            }
            projected_relationships.append(projected)
            counters["relationship_type"][str(relationship["relationship_type"])] += 1
            relationship_count += 1

        entry: dict[str, Any] = {
            "id": entity_id,
            "name": name,
            "type": record["type"],
            "version": record["version"],
            "lifecycle_status": record["lifecycle_status"],
            "tags": sorted(set(tags)),
            "state": state,
            "path": relative_path,
            "grounding_family": grounding_family,
            "evidence_source_kinds": sorted(source_kinds),
            "relationships": projected_relationships,
        }
        for optional_field in ("description", "consumption_form"):
            if optional_field in record:
                entry[optional_field] = record[optional_field]
        if admission_stage is not None:
            entry["admission_stage"] = admission_stage

        entries.append(entry)
        if "consumption_form" in entry:
            counters["consumption_form"][str(entry["consumption_form"])] += 1
        counters["lifecycle_status"][str(entry["lifecycle_status"])] += 1
        counters["state"][str(state)] += 1
        counters["grounding_family"][grounding_family] += 1
        counters["tags"].update(set(tags))

    entries.sort(key=lambda item: item["id"])
    expected = int(catalog.get("counts", {}).get("canonical", 0)) + int(
        catalog.get("counts", {}).get("retired", 0)
    )
    if len(entries) != expected:
        raise ValueError(
            f"discovery projection includes {len(entries)} canonical/retired records; "
            f"CATALOG.yaml counts declare {expected}"
        )

    facets = {key: _facet(counter) for key, counter in counters.items()}
    return {
        "schema_version": "1.0.0",
        "catalog_id": catalog.get("id"),
        "generated_from": "CATALOG.yaml",
        "counts": {"entries": len(entries), "relationships": relationship_count},
        "facets": facets,
        "entries": entries,
    }


def validate_schema(payload: dict[str, Any], schema_path: Path) -> list[str]:
    try:
        from jsonschema import Draft7Validator  # type: ignore
    except ImportError:
        print("ERROR: jsonschema is required (pip install jsonschema)", file=sys.stderr)
        raise SystemExit(1)
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft7Validator(schema)
    return [
        f"{'/'.join(str(part) for part in error.absolute_path) or '<root>'}: {error.message}"
        for error in validator.iter_errors(payload)
    ]


def render(payload: dict[str, Any]) -> str:
    return yaml.safe_dump(
        payload, sort_keys=False, allow_unicode=True,
        default_flow_style=False, width=1000
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--schema", type=Path, default=None)
    parser.add_argument("--check", action="store_true", help="fail if DISCOVERY.yaml is stale")
    args = parser.parse_args()

    root = args.catalog_root.resolve()
    output = args.output or root / "DISCOVERY.yaml"
    schema = args.schema or root / DEFAULT_SCHEMA
    try:
        payload = build_projection(root)
        errors = validate_schema(payload, schema)
        if errors:
            for error in errors:
                print(f"SCHEMA ERROR: {error}", file=sys.stderr)
            return 2
        rendered = render(payload)
        if args.check:
            if not output.is_file() or output.read_text(encoding="utf-8") != rendered:
                print(f"STALE: {output} differs from generated discovery projection", file=sys.stderr)
                return 3
            print(f"OK: {output} is current ({payload['counts']['entries']} entries)")
            return 0
        output.write_text(rendered, encoding="utf-8")
        print(f"Wrote {output} ({payload['counts']['entries']} entries)")
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
