# Full-coverage discovery: processes + capabilities + ECF (2026-12-01)

Extended the candidate queue from 2,000 to **5,971 candidates** with verified 100% coverage:

| Coverage target | Covered | How |
|---|---|---|
| All process records (cells, groups, L2 processes, L3 activities, L4 tasks) | **3,724 / 3,724** | one `process-deliverable` candidate per record (report form, source = record path) + 156 typed information-ish IO candidates (98 information, 31 document, 20 service_result, 6 decision) |
| All capabilities | **43 / 43** | one `capability-profile` candidate per capability record (document) + 48 artifact candidates (docs/views/visuals/reviews) |
| All ECF coordinates (7 domains x 7 lifecycle stages) | **49 / 49** | one `ecf-cell` candidate per domain x stage cell (dashboard capability map, source = ECF-CLASSIFICATION view + CATALOG) |
| Prior 2,000-queue | 2,000 | 1,352 data products (document), 400 event streams (feed), 200 metric measures (report), 48 capability artifacts |

**Totals:** 5,971 candidates — 4,028 report, 1,470 document, 420 feed, 53 dashboard.
Every candidate pre-passes the machine-testable admission criteria: valid `dea:information-asset-*` id, closed-vocabulary `consumption_form`, verifiable source (repository-path / published-document) — **0 failures**. Pending at gating: form confirmation vs consuming purpose, `maps-to` classification binding, steward review (reviewed -> canonical).

Each process/capability candidate carries its ECF coordinate (domain x stage) for traceability.

Files: candidates-full.tsv (flat), candidates-full.yaml (structured, includes coverage block).
