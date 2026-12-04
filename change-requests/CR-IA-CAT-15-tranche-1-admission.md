# CR-IA-CAT-15: Admission Tranche 1 — Process Deliverables, ECF Cell pr-operate

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-15 |
| **Title** | First per-tranche admission from the CR-IA-CAT-09 discovery queue: 27 process-deliverable assets in ECF cell `pr-operate` |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-09 (queue), CR-IA-CAT-10 (triage), CR-IA-CAT-12 (layout), CR-IA-CAT-14 (README/package standard) |

## 1. Summary

Admits the first tranche of the 5,971-candidate discovery queue: all **27 `process-deliverable` candidates whose source process sits in ECF cell `pr-operate`** (Party & Relationship / Operate), placed under `entities/v1-alpha/process/pr-operate/` per the CR-IA-CAT-12 grounding layout. Catalogue goes 58 -> 85 canonical.

## 2. Method

Each candidate passed the CR-IA-CAT-10 machine triage (id form, closed-vocabulary form, cited evidence, no duplicates/collisions). Each admitted record carries: the producing process as a `produces` relationship (source = `processes:*` id, target = the asset, direction preserved), a `maps-to` classification per the CR-IA-CAT-07 gating rule (21 pii, 6 internal; all targets in the vendored registry), a repository-path evidence source into dea-catalog-business-processes, the full four-stage ladder passage, governance block, and the CR-IA-CAT-14 12-section README + `evidence/` + `references/` package. Tranche manifest: `contributions/discovery/tranche-01-admitted-2026-12-04.yaml`.

## 3. Acceptance criteria

1. 27 new canonical records under `entities/v1-alpha/process/pr-operate/`, each with README + evidence + references package. 2. All gates Findings: 0 (85 records). 3. CATALOG.yaml regenerated in-branch: canonical 58 -> 85, open_change_requests 5 -> 6. 4. CR registered in `change-requests/README.md`. 5. Remaining 5,944 candidates stay queued for later tranches.
