# CR-IA-CAT-27: Admission Tranche 13 — Process Deliverables, ECF Cell ao-operate

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-27 |
| **Title** | Thirteenth per-tranche admission from the CR-IA-CAT-09 discovery queue: 152 process-deliverable assets in ECF cell `ao-operate` |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-15/16/18/21/22/23/24/25/26 (landed #18/#19/#21/#24/#25/#26/#27/#28/#29); CR-IA-CAT-09/10/12/14 |

## 1. Summary

Admits tranche 13: all **152 `process-deliverable` candidates whose source process sits in ECF cell `ao-operate`** (Agency & Organization / Operate), placed under `entities/v1-alpha/process/ao-operate/`. Catalogue goes 728 -> 880 canonical.

## 2. Method

Identical pipeline: CR-IA-CAT-10 triage (no collisions/duplicates), `produces` edge from the source `processes:*` record, `maps-to` classification per CR-IA-CAT-07 rule (152 internal), repository-path evidence, full ladder, governance, CR-IA-CAT-14 package. Manifest: `contributions/discovery/tranche-13-admitted-2026-12-04.yaml`.

## 3. Acceptance criteria

1. 152 new canonical records under `entities/v1-alpha/process/ao-operate/` with full packages. 2. All gates Findings: 0 (880 records). 3. CATALOG.yaml regenerated in-branch (canonical 728 -> 880, open_change_requests 15 -> 16). 4. CR registered. 5. Queue shrinks to 5,122 remaining.
