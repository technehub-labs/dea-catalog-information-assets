# CR-IA-CAT-09: Discovery Intake — 5,971 Candidate Information Assets

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-09 |
| **Title** | Discovery intake: full-coverage candidate queue (processes, capabilities, ECF cells, data products, event streams, metrics) |
| **Status** | Landed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalog bring-up (unblocks capabilities U-2) |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-01 |
| **Depends on** | CR-IA-CAT-07, CR-IA-CAT-08 |
| **Trigger** | Discovery pass over the technehub-labs org catalogues to size the remaining ingestion backlog. |

## 1. Executive summary

A full-coverage discovery queue of **5,971 candidate InformationAsset entities** is committed to `contributions/discovery/` for processing in later CR tranches. Coverage is verified 100%: all 3,724 process records, all 43 capabilities, all 49 ECF domain x stage cells, plus 2,000 data-product/event-stream/metric candidates. No records are admitted by this CR; `CATALOG.yaml` is unchanged (58 canonical).

## 2. Queue composition

| Origin | Count | Proposed form | Source |
|---|---:|---|---|
| Process deliverables (every process record) | 3,724 | report | dea-catalog-business-processes (record path each) |
| Process information IOs (typed information/document/decision/service_result) | 156 | report/document/feed | dea-catalog-business-processes IO declarations |
| Capability profiles + artifacts | 43 + 48 | document/dashboard | dea-catalog-business-capabilities |
| ECF cells (7 domains x 7 stages) | 49 | dashboard | capabilities CATALOG + ECF-CLASSIFICATION view |
| Data products / event streams / metric measures | 1,352 + 400 + 200 | document/feed/report | dea-catalog-data-products, dea-catalog-event-streams, dea-catalog-metrics |

## 3. Criteria pre-check

Every candidate pre-passes the machine-testable admission criteria (0 failures): valid `dea:information-asset-*` id, closed-vocabulary `consumption_form`, verifiable producing source (repository-path / published-document, D-9). Pending at gating: form confirmation, `maps-to` classification binding, steward review (reviewed -> canonical).

## 4. Scope

### In scope

1. `contributions/discovery/candidates-full-2026-12-01.yaml` (structured queue) and `coverage-report-2026-12-01.md`.
2. This CR + register row.

### Out of scope

1. Admitting any candidate (each tranche gets its own CR and ladder passage).
2. Any change to `entities/`, `CATALOG.yaml`, schemas, or vocabularies.

## 5. Acceptance criteria

1. All gates green; `CATALOG.yaml` unchanged (58 canonical, open_change_requests 0).
2. Queue file parses (Gate 1) and is listed in contributions/.

## 6. NOT-list

1. No record admissions in this CR.
2. No hand-edits to `CATALOG.yaml`.
