# CR-IA-CAT-35: Admission Tranche 21 — Mixed-Origin Batch (metrics, process-IOs, capability, ECF cells)

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-35 |
| **Title** | Batched admission of the non-process-deliverable queue origins: 495 assets into new `metric/` and `capability/` families plus `process/` IO cells |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-15..34 (landed #18/#19/#21/#24-#37); CR-IA-CAT-09/10/12/14 |

## 1. Summary

Admits 495 candidates in one batch: metric-measure 200 (-> `metric/<shard>/`), process-io-* 155 (-> `process/<cell>/`, with consumes/produces IO edges onto the source process), capability-profile 43 + capability-artifact 48 (-> `capability/<shard>/`), ecf-cell 49 (-> `capability/<ecf-cell>/`). New grounding families `metric/` and `capability/` are created with family READMEs. Catalogue goes 3,703 -> 4,198 canonical.

## 2. Method

Identical pipeline: CR-IA-CAT-10 triage (no collisions/duplicates), maps-to classification per CR-IA-CAT-07 rule (432 internal, 61 pii, 2 pci), repository-path evidence, full ladder, governance, CR-IA-CAT-14 packages. Process-IO records additionally carry the consumes/produces edge onto the declaring process (direction preserved). No invented predicates: metric/capability/ecf grounding is expressed by layout family only; formal `derived-from`/`represents` edges remain pending canonical targets. Manifest: `contributions/discovery/tranche-21-mixed-admitted-2026-12-04.yaml` (495 entries).

## 3. Acceptance criteria

1. 495 new canonical records across metric/, capability/, and process/ folders with full packages. 2. All gates Findings: 0 (4,198 records). 3. CATALOG.yaml regenerated in-branch (canonical 3703 -> 4198, open_change_requests 23 -> 24). 4. CR registered. 5. Queue shrinks to 1,804 remaining (data-products 1,352 + event-streams 400 + ... note: event streams counted under data-entity-pending family).
