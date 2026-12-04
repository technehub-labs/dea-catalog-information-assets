# AI Model

> AI model, also known Artificial Intelligence Model or as a machine learning algorithm, is a software resource representing specific instances of predictive algorithms based on training on particular datasets to perform specific or generalized activities. It is a software "component" that can be used to make predictions, classify data, or generate new data/information.

## Identity

| Field | Value |
|---|---|
| Id | `dea:information-asset-ai-model` |
| Name | AI Model |
| Type | InformationAsset |
| Consumption form | report |
| Version | 1.0.0 |
| Lifecycle status | active |

## Definition

The blockquote above is the canonical `description` from the YAML record, quoted verbatim. Any text below is explanatory and non-canonical.

## Business Relevance

Partially documented: the canonical description names the consuming purpose. No separate evidence of the business concern or audience is recorded.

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

- `dea:information-class-confidential` (kind `related`) - Classification binding: proposed dea:information-class-confidential per CR-IA-CAT-07 gating (party/customer-derived -> pii, billing/payment-derived -> pci, competitor/security intelligence -> confidential, else internal). Recorded as kind related pending a metamodel classification mapping kind (CR-IA-CAT-02 §2).

## Evidence and Provenance

- published-document: ABE_to_Entity_Mapping.md (abe_id 115)

Rationale: ABE 115 ("AI Model") is mapped to entity entry(ies) in the ABE-to-Entity mapping document; producing source corroborated at admission per FOUNDATIONS D-9. Gated through the CR-IA-CAT-07 admission analysis.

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
