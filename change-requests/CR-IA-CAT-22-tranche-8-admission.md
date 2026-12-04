# CR-IA-CAT-22: Admission Tranche 8 — Process Deliverables, ECF Cell ao-activate

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-22 |
| **Title** | Eighth per-tranche admission from the CR-IA-CAT-09 discovery queue: 27 process-deliverable assets in ECF cell `ao-activate` (opens the Agency & Organization domain) |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-15/16/18/21 (landed #18/#19/#21/#24); CR-IA-CAT-09/10/12/14 |

## 1. Summary

Admits tranche 8: all **27 `process-deliverable` candidates whose source process sits in ECF cell `ao-activate`** (Agency & Organization / Activate) — first cell of the ao domain. Placed under `entities/v1-alpha/process/ao-activate/`. Catalogue goes 268 -> 295 canonical.

## 2. Method

Identical pipeline: CR-IA-CAT-10 triage (no collisions/duplicates), `produces` edge from the source `processes:*` record, `maps-to` classification per CR-IA-CAT-07 rule (27 internal), repository-path evidence, full ladder, governance, CR-IA-CAT-14 package. Manifest: `contributions/discovery/tranche-08-admitted-2026-12-04.yaml`.

## 3. Acceptance criteria

1. 27 new canonical records under `entities/v1-alpha/process/ao-activate/` with full packages. 2. All gates Findings: 0 (295 records). 3. CATALOG.yaml regenerated in-branch (canonical 268 -> 295, open_change_requests 10 -> 11). 4. CR registered. 5. Queue shrinks to 5,707 remaining.
