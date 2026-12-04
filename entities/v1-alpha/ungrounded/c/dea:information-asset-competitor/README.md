# Competitor

> The Competitor ABE identifies other providers who compete in the same market segments, accumulates intelligence about the competitors, including products (price, Key Performance Indicators and so forth). The Competitor ABE provides information relative to the analysis of intelligence pertaining to an enterprise’s competitors. It is crucial to understand who the competitors are, what their products are, what the target markets for their products are, and how successful their products are. The Competitor ABE and Competitor entities also comprise the following level-two ABEs Competitor Intelligence A variety of Product domain ABEs relative to Competitors

## Identity

| Field | Value |
|---|---|
| Id | `dea:information-asset-competitor` |
| Name | Competitor |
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

- `dea:information-class-confidential` (kind `related`) - Classification binding: proposed dea:information-class-confidential per CR-IA-CAT-07 gating (party/customer-derived -> pii, billing/payment-derived -> pci, competitor/security intelligence -> confidential, else internal). Recorded as kind related pending a metamodel classification mapping kind (CR-IA-CAT-02 §2).

## Evidence and Provenance

- published-document: ABE_to_Entity_Mapping.md (abe_id 3)

Rationale: ABE 3 ("Competitor") is mapped to entity entry(ies) in the ABE-to-Entity mapping document; producing source corroborated at admission per FOUNDATIONS D-9. Gated through the CR-IA-CAT-07 admission analysis.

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
