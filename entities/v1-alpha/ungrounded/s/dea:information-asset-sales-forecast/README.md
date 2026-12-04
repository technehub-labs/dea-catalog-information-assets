# Sales Forecast

> Sales forecasts built from the opportunity pipeline, consumed as a report by sales leadership and finance to plan revenue and quotas; need-to-know due to pipeline sensitivity.

## Identity

| Field | Value |
|---|---|
| Id | `dea:information-asset-sales-forecast` |
| Name | Sales Forecast |
| Type | InformationAsset |
| Consumption form | report |
| Version | 1.0.0 |
| Lifecycle status | active |

## Definition

The blockquote above is the canonical `description` from the YAML record, quoted verbatim. Any text below is explanatory and non-canonical.

## Business Relevance

Not documented: no business or operational concern is documented beyond the canonical description.

## Information Scope

Not documented: subject matter, granularity, and scope boundaries are not recorded in the canonical record or cited evidence.

## Consumption and Usage

Partially documented: consumption form is declared as `report`. Intended consumers, access method, and usage scenarios are not documented.

## Decision Relevance

Not documented: no decision, judgement, or action supported by this asset is documented.

## Relationships and Dependencies

The canonical record declares no produces/consumes/derived-from/represents relationship instances.
- `maps-to` -> `dea:information-class-confidential` (classification crosswalk; see Classification and Handling)
- `derived-from` (Data Entity): pending - no canonical data-entity ids exist yet (dea-catalog-data-entities unpopulated; FOUNDATIONS D-9).

## Classification and Handling

- `dea:information-class-confidential` (kind `related`) - Classification binding: proposed dea:information-class-confidential per CR-IA-CAT-08 recheck (sales forecast carries pipeline sensitivity -> confidential; market forecast -> internal). Recorded as kind related pending a metamodel classification mapping kind (CR-IA-CAT-02 §2).

## Evidence and Provenance

- published-document: ABE_to_Entity_Mapping.md (abe_id 15)
- repository-path: technehub-labs/dea-catalog-business-objects:entities/v1-alpha/forecast-um3az3/objects-object-forecast-um3az3.yaml

Rationale: ABE 15 ("Sales Forecast") is documented in the ABE-to-Entity mapping and corresponds to the canonical Forecast business object in dea-catalog-business-objects; corroborated at admission per FOUNDATIONS D-9 during the CR-IA-CAT-08 recheck of deferred entries.

Admission ladder: candidate (2026-12-01, Emmanuel A. Otchere) -> corroborated (2026-12-01, Emmanuel A. Otchere) -> reviewed (2026-12-01, Emmanuel A. Otchere) -> canonical (2026-12-01, Emmanuel A. Otchere).

## Quality and Limitations

Not assessed: no completeness, accuracy, timeliness, or consistency characteristics have been evaluated for this asset; do not treat absence of findings as evidence of quality.

## Ownership and Governance

- functional_owner: Emmanuel A. Otchere
- steward: Emmanuel A. Otchere
- approval_status: approved (review_date 2026-12-01)

## Lifecycle and Change

- lifecycle_status: active; version 1.0.0
- created 2026-12-01 by Emmanuel A. Otchere; updated 2026-12-01
- refresh cadence and retirement criteria: not documented.
