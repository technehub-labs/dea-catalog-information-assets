# Metamodel Explorer Entity Graph

> The generated metamodel entity graph and rendered diagram powering the Metamodel Explorer viewer, consumed for browsing the 163-concept inventory, catalog allocations, and entity statuses.

## Identity

| Field | Value |
|---|---|
| Id | `dea:information-asset-metamodel-explorer-graph` |
| Name | Metamodel Explorer Entity Graph |
| Type | InformationAsset |
| Consumption form | dashboard |
| Version | 1.0.0 |
| Lifecycle status | active |

## Definition

The blockquote above is the canonical `description` from the YAML record, quoted verbatim. Any text below is explanatory and non-canonical.

## Business Relevance

Not documented: no business or operational concern is documented beyond the canonical description.

## Information Scope

Not documented: subject matter, granularity, and scope boundaries are not recorded in the canonical record or cited evidence.

## Consumption and Usage

Partially documented: consumption form is declared as `dashboard`. Intended consumers, access method, and usage scenarios are not documented.

## Decision Relevance

Not documented: no decision, judgement, or action supported by this asset is documented.

## Relationships and Dependencies

The canonical record declares no produces/consumes/derived-from/represents relationship instances.
- `maps-to` -> `dea:information-class-internal` (classification crosswalk; see Classification and Handling)
- `derived-from` (Data Entity): pending - no canonical data-entity ids exist yet (dea-catalog-data-entities unpopulated; FOUNDATIONS D-9).

## Classification and Handling

- `dea:information-class-internal` (kind `related`) - Classification binding: Internal: the rendered metamodel inventory for the Metamodel Explorer viewer; no regulated content. Recorded as kind related pending a metamodel classification mapping kind (CR-IA-CAT-02 §2).

## Evidence and Provenance

- repository-path: technehub-labs/dea-metamodel:viewer/entity-graph.json
- repository-path: technehub-labs/dea-metamodel:viewer/metamodel.svg

Rationale: Generated from the pinned OpenDEAM root model by the entity-graph generator with a schema check and bot-committed SVG render in CI; consumed by the published viewer. Corroborated at admission.

Admission ladder: candidate (2026-10-29, Emmanuel A. Otchere) -> corroborated (2026-10-29, Emmanuel A. Otchere) -> reviewed (2026-10-29, Emmanuel A. Otchere) -> canonical (2026-10-29, Emmanuel A. Otchere).

## Quality and Limitations

Not assessed: no completeness, accuracy, timeliness, or consistency characteristics have been evaluated for this asset; do not treat absence of findings as evidence of quality.

## Ownership and Governance

- functional_owner: Emmanuel A. Otchere
- steward: Emmanuel A. Otchere
- approval_status: approved (review_date 2026-10-29)

## Lifecycle and Change

- lifecycle_status: active; version 1.0.0
- created 2026-10-29 by Emmanuel A. Otchere; updated 2026-10-29
- refresh cadence and retirement criteria: not documented.
