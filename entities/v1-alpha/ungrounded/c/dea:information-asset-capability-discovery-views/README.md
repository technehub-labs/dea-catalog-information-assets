# Capability Discovery Views

> Four generated discovery views over the 29 canonical business capabilities (index, ECF classification, outcomes overview, related-capabilities map) consumed for enterprise-architecture discovery and navigation.

## Identity

| Field | Value |
|---|---|
| Id | `dea:information-asset-capability-discovery-views` |
| Name | Capability Discovery Views |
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

- `dea:information-class-internal` (kind `related`) - Classification binding: Internal: derived views over canonical records for enterprise-architecture discovery; no regulated content. Recorded as kind related pending a metamodel classification mapping kind (CR-IA-CAT-02 §2).

## Evidence and Provenance

- repository-path: technehub-labs/dea-catalog-business-capabilities:docs/views/CAPABILITY-INDEX.md
- repository-path: technehub-labs/dea-catalog-business-capabilities:docs/views/ECF-CLASSIFICATION.md
- repository-path: technehub-labs/dea-catalog-business-capabilities:docs/views/OUTCOMES-OVERVIEW.md
- repository-path: technehub-labs/dea-catalog-business-capabilities:docs/views/RELATED-CAPABILITIES.md

Rationale: The views are generated from the canonical records by a gate-checked generator (CR-DEA-BC-47) with a freshness gate in CI; identity and content live in the records. Corroborated at admission.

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
