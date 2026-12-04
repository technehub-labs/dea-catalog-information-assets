# CR-IA-CAT-17: Admission Tranche 3 — Process Deliverables, ECF Cell pr-activate

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-17 |
| **Title** | Third per-tranche admission from the CR-IA-CAT-09 discovery queue: 27 process-deliverable assets in ECF cell `pr-activate` |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-15, CR-IA-CAT-16 (tranches 1-2, landed #18/#19); CR-IA-CAT-09/10/12/14 |

## 1. Summary

Admits tranche 3: all **27 `process-deliverable` candidates whose source process sits in ECF cell `pr-activate`** (Party & Relationship / Activate), placed under `entities/v1-alpha/process/pr-activate/`. Catalogue goes 112 -> 139 canonical.

## 2. Method

Identical pipeline to tranches 1-2: CR-IA-CAT-10 machine triage (no collisions/duplicates), `produces` edge from the source `processes:*` record (direction preserved), `maps-to` classification per the CR-IA-CAT-07 rule (14 pii, 13 internal; targets in the vendored registry), repository-path evidence, full four-stage ladder, governance, CR-IA-CAT-14 12-section README + `evidence/` + `references/` package. Manifest: `contributions/discovery/tranche-03-admitted-2026-12-04.yaml`.

## 3. Acceptance criteria

1. 27 new canonical records under `entities/v1-alpha/process/pr-activate/` with full packages. 2. All gates Findings: 0 (139 records). 3. CATALOG.yaml regenerated in-branch: canonical 112 -> 139, open_change_requests 7 -> 8. 4. CR registered in `change-requests/README.md`. 5. Remaining 5,890 candidates stay queued.
