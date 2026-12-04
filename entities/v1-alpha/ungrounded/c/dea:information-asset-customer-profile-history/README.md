# Customer Profile and Relationship History

> The customer profile and relationship history consumed by Manage Customer Relationship: the standing record of the customer, their relationship state, and interaction history, sourced from the CRM system of record.

## Identity

| Field | Value |
|---|---|
| Id | `dea:information-asset-customer-profile-history` |
| Name | Customer Profile and Relationship History |
| Type | InformationAsset |
| Consumption form | feed |
| Version | 1.0.0 |
| Lifecycle status | active |

## Definition

The blockquote above is the canonical `description` from the YAML record, quoted verbatim. Any text below is explanatory and non-canonical.

## Business Relevance

Not documented: no business or operational concern is documented beyond the canonical description.

## Information Scope

Not documented: subject matter, granularity, and scope boundaries are not recorded in the canonical record or cited evidence.

## Consumption and Usage

Partially documented: consumption form is declared as `feed`. Intended consumers, access method, and usage scenarios are not documented.

## Decision Relevance

Not documented: no decision, judgement, or action supported by this asset is documented.

## Relationships and Dependencies

Declared in the canonical record (predicate, direction source-to-target, target):
- `consumes` -> `dea:information-asset-customer-profile-history`
- `derived-from` (Data Entity): pending - no canonical data-entity ids exist yet (dea-catalog-data-entities unpopulated; FOUNDATIONS D-9).

## Classification and Handling

Deferred: no maps-to classification binding; deferral recorded per the record standard.

## Evidence and Provenance

- repository-path: technehub-labs/dea-catalog-business-processes:entities/v1-alpha/pr-operate/Customer-Lifecycle-Management/Manage-Customer-Relationship/processes-process-pr-operate-bbe384.yaml (EXT-12 inputs[0])

Rationale: The declaring process record is the consuming source (EXT-12 pilot): the input is information in consumable form (a standing feed from the CRM). Corroborated at admission.

Admission ladder: candidate (2026-11-02, Emmanuel A. Otchere) -> corroborated (2026-11-02, Emmanuel A. Otchere) -> reviewed (2026-11-02, Emmanuel A. Otchere) -> canonical (2026-11-02, Emmanuel A. Otchere).

## Quality and Limitations

Not assessed: no completeness, accuracy, timeliness, or consistency characteristics have been evaluated for this asset; do not treat absence of findings as evidence of quality.

## Ownership and Governance

- functional_owner: Emmanuel A. Otchere
- steward: Emmanuel A. Otchere
- approval_status: approved (review_date 2026-11-02)

## Lifecycle and Change

- lifecycle_status: active; version 1.0.0
- created 2026-11-02 by Emmanuel A. Otchere; updated 2026-11-02
- refresh cadence and retirement criteria: not documented.
