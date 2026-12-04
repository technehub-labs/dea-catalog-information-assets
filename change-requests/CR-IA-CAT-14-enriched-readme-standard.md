# CR-IA-CAT-14: Enriched Information Asset Documentation Standard and README Migration

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-14 |
| **Title** | Enriched Information Asset Documentation Standard and README Migration |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-13 (landed, #16) |
| **Canonical data changes** | None |

## 1. Summary

Implements the CR-IA-CAT-13 findings: ratifies the 12-section per-record README contract, updates `docs/RECORD-STANDARD.md`, adds `docs/RECORD-TEMPLATE.md` (with a worked example traceable to a canonical record), extends Gate 6 (`check_record_documentation.py`) with structural and canonical-consistency checks while preserving all existing checks, migrates all 58 canonical READMEs, and produces a migration report. No canonical YAML, classification, relationship, identity, or `CATALOG.yaml` entity change.

## 2. Changes

1. `docs/RECORD-STANDARD.md` — section 3 rewritten to the 12-section contract with the status vocabulary; Gate 6 check list extended.
2. `docs/RECORD-TEMPLATE.md` — reusable template + worked example (`dea:information-asset-capability-discovery-views`).
3. `scripts/check_record_documentation.py` — 12 sections in prescribed order; preserved checks (blockquote verbatim, evidence substance, deferral marker); added: Identity carries canonical id/name/form matching YAML; every declared relationship predicate+target preserved in Relationships and Dependencies; maps-to targets reflected in Classification and Handling.
4. 58 record READMEs migrated to the 12-section structure; content derived strictly from canonical YAML, with honest states (`Not documented` / `Not assessed` / `Pending validation`) where no evidence exists — nothing fabricated.
5. `docs/assessments/readme-migration-2026-12-04.md` — migration and conformance report.
6. `CATALOG.yaml` regenerated in-branch: only `open_change_requests` 4 -> 5; entity entries unchanged.

## 3. Conformance results

- 58/58 canonical records migrated; Gate 6 passes with Findings: 0 (structure, order, blockquote, identity/form consistency, relationship preservation, classification/deferral).
- Section coverage after migration: Identity, Definition, Relationships, Evidence/Provenance, Ownership/Governance, Lifecycle populated 58/58 from canonical YAML; Business Relevance / Information Scope / Decision Relevance / Quality carry explicit honest states (not fabricated).
- 18 classification deferrals remain visible as `Deferred:` notes.
- 61 produces / 4 consumes / 40 maps-to relationship endpoints preserved verbatim.

## 4. Acceptance criteria

All 14 criteria of the CR-IA-CAT-14 proposal are met: contract documented; template + guidance conform; existing Gate 6 behaviour preserved; validator covers all canonical records; relationship predicates/endpoints/direction preserved; worked example traceable; 58/58 migrated and passing structural + consistency validation; gaps explicit; deferrals visible; no unapproved canonical changes; migration report committed; gates green locally (CI on the PR).

## 5. Extension applied before merge: §13 Information Asset Folder Scaffold and Reference Package

Per the CR-14 extension (§13), every canonical Information Asset folder now carries the required baseline package:

- `<canonical-id>.yaml` (canonical entity declaration, unchanged)
- `README.md` (12-section entry point, from this CR)
- `evidence/README.md` — evidence navigation: canonical sources, rationale, register note, retained-material status (58/58)
- `references/README.md` — declared relationships (predicate/target/direction preserved), pending relationships, external references, optional-component status (58/58)

Canonical folder paths are unchanged; no optional directories were created (none have supported material — §13.3). Gate 6 additionally enforces §13.7: baseline files exist, folder name matches the canonical id, README navigation links resolve, and relationship endpoints agree with the YAML. No `package.yaml` was introduced (optional per §13.6; canonical attributes are not duplicated). Migration report updated with package-baseline coverage: 58/58 packages compliant.
