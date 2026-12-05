# Catalogue Discovery

**CR-IA-CAT-37** introduces `DISCOVERY.yaml`, a generated lookup projection for canonical Information Asset records.

## Authority and data flow

- Canonical entity YAML is authoritative for entity attributes, lifecycle, evidence, provenance and asserted relationship instances.
- `CATALOG.yaml` is the generated structural inventory and authoritative source for record paths, catalogue state and inventory counts.
- `DISCOVERY.yaml` is a generated, denormalized navigation projection. It is not independently editable and does not establish semantic facts.
- The JSON Schema in `schemas/discovery-index.schema.json` constrains the projection contract.

The generator reads each canonical/retired record path from `CATALOG.yaml` and projects only declared fields. A mismatch, missing canonical record, duplicate identifier or unsupported path family is an error rather than a silent omission.

## Discovery by audience

| Audience | Discovery route | Authority to consult |
|---|---|---|
| Business users | Search `entries[].name` and `entries[].description`; filter by `consumption_form` and tags | Canonical record and its README for purpose, usage and limitations |
| Enterprise architects | Filter by lifecycle, grounding family and relationship type; follow source and target IDs | Canonical relationship instance for exact predicate and direction |
| Information governance | Filter by lifecycle and evidence source kind; resolve an asset ID | Canonical record's evidence and governance fields |
| Technical consumers and agents | Read the projection, resolve `path`, then load canonical YAML | Canonical YAML, not the projection, for decisions or semantic assertions |

## Projection fields

Each entry contains the canonical ID, name, type, version, lifecycle status, optional description and consumption form, tags, structural catalogue state, canonical record path, path-derived grounding family, evidence source kinds, latest admission-ladder stage and asserted relationship identity/direction fields.

`grounding_family` is derived only from the first path segment below `entities/v1-alpha/`. The current governed storage families are `process`, `capability`, `metric` and `ungrounded`. This is a path-derived navigation value, not an exhaustive semantic taxonomy; adding a new storage family requires updating the projection schema and generator together. It describes repository organization, not ECF coordinates, classification, semantic domain or lineage.

`admission_stage` is the last stage recorded in `provenance.ladder_passage`. It is not lifecycle status and does not independently validate evidence. `evidence_source_kinds` identifies declared source categories; it does not prove source existence or sufficiency.

Relationship objects preserve the canonical `id` (when present), `source_id`, `target_id`, `relationship_type` and `direction` (when present). No inverse edges are generated. Capability `realization.information` references are not converted into relationship instances.

## Local use

From the repository root:

```bash
# Find by exact ID or name/description text
grep -n -A8 'dea:information-asset-example' DISCOVERY.yaml
grep -n -i -A4 'forecast' DISCOVERY.yaml

# Generate after an approved canonical or inventory change
python3 scripts/generate_discovery.py

# Check deterministic freshness and strict source fidelity
python3 scripts/generate_discovery.py --check
python3 scripts/check_discovery_index.py --strict --schema schemas/discovery-index.schema.json
```

The projection is YAML, not a hosted search service. Consumers may build local indexes or user interfaces from it, but those are downstream implementations and must resolve canonical records before relying on entity details.

## Validation

CI runs the generator in check mode and the strict discovery-index validator after the existing structural inventory checks. A changed canonical record or `CATALOG.yaml` entry requires regeneration of `DISCOVERY.yaml` in the same change.
