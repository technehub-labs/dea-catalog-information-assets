# CR-IA-CAT-31: Admission Tranche 17 — Finance & Accounting Domain Batch (all seven fa cells)

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-31 |
| **Title** | Batched per-tranche admission: 564 process-deliverable assets across all fa cells (completes the F&A domain) |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-15..30 (landed #18/#19/#21/#24-#33); CR-IA-CAT-09/10/12/14 |

## 1. Summary

Admits the F&A domain as one batch: **564 `process-deliverable` candidates** — fa-activate 27, fa-conceive 27, fa-design 102, fa-build 102, fa-improve 77, fa-operate 202, fa-retire 27 — completing all seven `fa-*` cells. Catalogue goes 1,677 -> 2,241 canonical.

## 2. Method

Identical pipeline per candidate: CR-IA-CAT-10 triage (no collisions/duplicates), `produces` edge from the source `processes:*` record, `maps-to` classification per CR-IA-CAT-07 rule (519 internal, 45 pci — billing/payment-derived names in fa-activate and fa-operate), repository-path evidence, full ladder, governance, CR-IA-CAT-14 package. Batch manifest: `contributions/discovery/tranche-17-fa-admitted-2026-12-04.yaml` (564 entries).

## 3. Acceptance criteria

1. 564 new canonical records across the seven fa cell folders with full packages. 2. All gates Findings: 0 (2,241 records). 3. CATALOG.yaml regenerated in-branch (canonical 1677 -> 2241, open_change_requests 19 -> 20). 4. CR registered. 5. Queue shrinks to 3,761 remaining.
