# CR-IA-CAT-37: Generated Catalogue Discovery Projection and Inventory

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-37 |
| **Title** | Establish a generated discovery projection and inventory for canonical Information Assets |
| **Status** | In Progress (implementation PR #42 merged; generated projection and validation follow-up pending) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-05 |
| **Depends on** | CR-IA-CAT-02 entity schema; CR-IA-CAT-12 grounding-based layout; CR-IA-CAT-14 record documentation standard; CR-IA-CAT-36 README architecture |
| **Canonical data changes** | None |

## 1. Summary

Establish a generated, machine-readable discovery projection that makes the Information Asset catalogue meaningfully searchable and navigable without changing the canonical record contract or overloading `CATALOG.yaml`.

The current `CATALOG.yaml` is a structural inventory. Its entity entries expose identifier, type, catalogue state, path, subtree counts, last-modified date, version and lifecycle status. They do not expose several useful discovery attributes already present in canonical Information Asset records, including name, description, consumption form, tags and asserted relationship instances.

This CR introduces a derived discovery artefact, its schema, a deterministic generator and a freshness/structural validator. It also documents human and machine discovery routes. Canonical entity YAML remains authoritative; `CATALOG.yaml` remains the structural inventory; the new projection is explicitly derived and must never become a second source of canonical values.

## 2. Verified current-state baseline

Repository reconnaissance at main commit `afe624f1cb3c71d6266aca1b3fe5d83892465230` confirms:

1. `CATALOG.yaml` contains 4,198 entity entries and reports 4,198 canonical records, zero candidates, zero retired records and 24 open change requests.
2. The catalogue index schema constrains each entity entry to structural fields: `id`, `type`, `state`, `path`, subtree counts, `last_modified`, `version` and `lifecycle_status`.
3. The Information Asset entity schema already defines `name`, `description`, `consumption_form`, `tags`, `evidence`, `provenance`, `governance` and `relationships`.
4. The canonical record standard requires a meaningful name and description, a consumption form, evidence, provenance, governance and relationship fidelity.
5. The current grounding-based storage layout distinguishes `process/`, `capability/` and `ungrounded/` families. These are storage/navigation families and must not be presented as new semantic classifications.
6. CR-IA-CAT-36 has been implemented by merged PR #40. Its register entry should be reconciled from Proposed to Landed (PR #40); the historical CR document itself remains unchanged.

The discovery projection must be generated from the canonical records and current structural index, not from README prose, admission manifests or manually curated duplicate data.

## 3. Objectives

1. Enable lookup by canonical identifier and consumer-facing name.
2. Support text-oriented discovery using canonical name and description.
3. Enable filtering/faceting by declared consumption form, tags, lifecycle status, catalogue state and storage/grounding family.
4. Make asserted relationship instances discoverable with exact predicate, source, target and direction.
5. Expose evidence-source kinds and the latest admission-ladder stage as clearly labelled discovery metadata, without copying evidence assertions or conflating admission maturity with lifecycle.
6. Provide deterministic generation, schema validation and freshness checks in CI.
7. Document how business, architecture, governance and technical users can discover and resolve records.

## 4. Discovery projection contract

Add a generated root-level `DISCOVERY.yaml` (name may be adjusted only if an established repository convention requires it). It is a derived navigation projection, not a canonical catalogue or a replacement for `CATALOG.yaml`.

Each discovery entry should contain only fields sourced from canonical YAML or explicitly identified as derived:

| Field | Source | Interpretation |
|---|---|---|
| `id` | Canonical record | Stable Information Asset identifier |
| `name` | Canonical record | Consumer-facing name |
| `description` | Canonical record | Canonical description for text search and context |
| `type` | Canonical record | Entity type |
| `version` | Canonical record | Entity version |
| `lifecycle_status` | Canonical record | Entity lifecycle, not admission maturity |
| `consumption_form` | Canonical record | Normative closed-vocabulary form |
| `tags` | Canonical record | Declared tags, preserving exact values |
| `state` | `CATALOG.yaml` | Structural catalogue state |
| `path` | `CATALOG.yaml` | Canonical record path |
| `grounding_family` | Derived from path | Storage/navigation family only: process, capability or ungrounded |
| `evidence_source_kinds` | Canonical `evidence.sources[].kind` | Distinct source kinds only; do not copy or reinterpret evidence references |
| `admission_stage` | Latest entry in canonical `provenance.ladder_passage` | Evidence/admission maturity; keep distinct from lifecycle status |
| `relationships` | Canonical `relationships[]` | Preserve relationship id, source_id, target_id, relationship_type and direction exactly |

The projection may include generated aggregate facets/counts for consumption form, lifecycle status, catalogue state, grounding family, tags and relationship type. Every aggregate must be reproducible from the entries and must not be manually maintained.

### 4.1 Relationship fidelity

Relationship objects must preserve the canonical values and direction. Do not invert relationships to make navigation appear symmetrical. In particular:

- Information Asset to Information Class `maps-to` assertions remain as recorded.
- Information Asset `derived-from` assertions remain conditional on canonical Data Entity targets and are included only when actually asserted.
- Process `produces` / `consumes` instances may identify a process as `source_id` and the Information Asset as `target_id`; preserve that exact direction.
- Capability `realization.information` references are not relationship instances in this catalogue and must not be fabricated into the relationships array.

### 4.2 Derived path metadata

The `grounding_family` value may be derived from the first directory below `entities/v1-alpha/`. It describes the repository layout, not the Information Asset's semantic domain, ECF coordinate, lineage or classification. Do not infer an ECF coordinate from a directory name unless a later CR establishes a validated mapping.

### 4.3 Evidence and provenance safeguards

The projection may expose evidence source kinds and the latest admission-ladder stage for discovery and triage. It must not imply that a source kind proves source validity, that admission stage is lifecycle status, or that the projection itself is evidence. Evidence references and rationale remain authoritative only in canonical YAML and the record package.

## 5. Generation and validation

Introduce:

- `scripts/generate_discovery.py`: deterministic generator reading `CATALOG.yaml` and the canonical YAML files referenced by its entity entries.
- `schemas/discovery-index.schema.json`: strict schema for the projection, including required fields, closed enums where applicable and relationship shape.
- `scripts/check_discovery_index.py`: validates schema, uniqueness, source-to-projection fidelity, path resolution, relationship preservation and projection freshness.
- CI integration in `.github/workflows/validate-catalogue.yml`: generate/check the committed projection and run strict validation.

The generator must:

1. Include only entries whose canonical YAML is present and parseable. Missing or malformed canonical records must fail validation rather than silently disappear.
2. Reconcile every projection entry to exactly one `CATALOG.yaml` entry and canonical record.
3. Sort entries and facets deterministically.
4. Preserve canonical strings and relationship values without normalization that changes meaning.
5. Avoid modifying `CATALOG.yaml` or canonical records.
6. Provide a check mode that exits non-zero when the committed `DISCOVERY.yaml` is stale.
7. Report actionable diagnostics identifying the record id and field when a projection mismatch occurs.

No manual edits to `DISCOVERY.yaml` are permitted.

## 6. Human and machine discovery experience

Update the root README and add `docs/DISCOVERY.md` to describe:

- **Business users:** search by familiar asset name, description and consumption form; follow the canonical record for ownership, usage and limitations.
- **Enterprise architects:** filter by lifecycle, grounding family and asserted relationships; follow source and target identifiers without inferring unasserted edges.
- **Information governance:** discover declared classification mappings, evidence source kinds and ownership via the canonical record package.
- **Technical consumers and agents:** use `DISCOVERY.yaml` as a generated lookup projection, then resolve `path` and read canonical YAML before making decisions or asserting semantics.

Provide simple local command examples using standard repository tooling (for example `grep`/Python/YAML processing). Do not claim that GitHub's repository UI provides full-text semantic search or introduce a hosted search service, web application, API endpoint or runtime integration in this CR.

## 7. Scope and non-goals

In scope:

- generated discovery projection and schema;
- deterministic generator and strict freshness/fidelity validator;
- CI integration;
- README discovery guidance and `docs/DISCOVERY.md`;
- reconciliation of the CR-IA-CAT-36 register status to Landed (PR #40), without rewriting the historical CR document.

Out of scope:

- canonical Information Asset YAML changes;
- changes to the entity or relationship metamodel/schema;
- new relationship predicates or inferred inverse edges;
- reclassification, new admissions or changes to lifecycle values;
- changes to `CATALOG.yaml` schema or its role as structural inventory;
- per-record folder/package enrichment (reserved for CR-IA-CAT-38);
- a hosted search UI, GitHub Pages application, API, database or runtime integration;
- ECF coordinate inference from path names.

## 8. Acceptance criteria

1. `DISCOVERY.yaml` is generated deterministically from `CATALOG.yaml` and canonical record YAML.
2. Every canonical record represented in the structural inventory appears exactly once in the projection; no orphan projection entries exist.
3. Discovery entries expose the defined identity, descriptive, consumption, lifecycle, tag, path and relationship fields without creating new canonical values.
4. Relationship predicate, source, target and direction match canonical YAML exactly.
5. Grounding family is explicitly documented as path-derived navigation metadata, not semantic classification.
6. Evidence source kinds and admission stage are clearly distinguished from evidence validity and lifecycle status.
7. Facet aggregates, if included, reconcile exactly to projection entries.
8. Schema validation, source fidelity, path resolution and freshness checks are wired into CI and pass.
9. Root README and `docs/DISCOVERY.md` explain discovery routes and authority boundaries for human and machine consumers.
10. `CATALOG.yaml` remains unchanged in schema and responsibility; canonical entity YAML and normative metamodel remain unchanged.
11. CR-IA-CAT-36 is shown as Landed (PR #40) in the register; the immutable historical CR document is not rewritten.
12. The change introduces no hosted service, unsupported semantic inference or new repository authority.

## 9. Implementation sequence

1. Implement the projection schema and generator against a representative sample, then run across the complete catalogue.
2. Generate `DISCOVERY.yaml` and inspect counts, field coverage, duplicate IDs and relationship fidelity.
3. Implement the strict validator and add it to CI.
4. Add human discovery guidance and update the README.
5. Reconcile the CR register status for CR-IA-CAT-36.
6. Run all existing catalogue and authorship gates plus the new discovery gates; report the exact counts and any exceptions.

This CR authorizes the discovery projection and validation design only upon approval and merge. Implementation should be delivered in a separate implementation PR.
