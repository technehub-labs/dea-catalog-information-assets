# CR-IA-CAT-10: Admission Initiation — Triage of the CR-IA-CAT-09 Discovery Queue

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-10 |
| **Title** | Initiate the 5,971 queued discovery candidates through the admission gate (machine triage; no admissions yet) |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalog bring-up (unblocks capabilities U-2) |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-09 |
| **Trigger** | CR-IA-CAT-09 committed a 5,971-candidate discovery queue to `contributions/discovery/`. This CR initiates those candidates through the admission gate: machine re-validation plus proposed classification bindings, with the triage report committed as evidence. |

## 1. Executive summary

All **5,971** queued candidates were re-validated against the machine-testable admission criteria (FOUNDATIONS D-4/D-9): `dea:information-asset-*` id form, closed-vocabulary `consumption_form`, cited evidence source, and duplicate/canonical-collision checks. Outcome: **5,971 qualify / 0 reject**. Each qualifying candidate also carries a proposed `maps-to` classification per the CR-IA-CAT-07 gating rule. **No records are admitted** — the catalogue remains at 58 canonical; CATALOG.yaml is unchanged.

## 2. Method

1. Parse `contributions/discovery/candidates-full-2026-12-01.yaml` (5,971 candidates, all `status: candidate`, 5,971 unique proposed ids).
2. Per candidate: id-form regex, `consumption_form` in the closed schema enum (report/dashboard/document/feed/other), non-empty `evidence`, no duplicate id, no collision with the 58 canonical ids in CATALOG.yaml.
3. Proposed classification binding (CR-IA-CAT-07 rule): party/customer/demographic/profile-derived -> `dea:information-class-pii`; billing/payment/invoice-derived -> `dea:information-class-pci`; competitor/security-intelligence -> `dea:information-class-confidential`; else `dea:information-class-internal`. All proposed targets exist in the vendored registry (`reconciliation/information-class-registry.yaml`).

## 3. Results (see `contributions/discovery/admission-triage-2026-12-04.md`)

| Cut | Breakdown |
|---|---|
| Verdicts | 5,971 qualify / 0 reject |
| By origin | process-deliverable 3,724; data-product 1,352; event-stream 400; metric-measure 200; process-io-information 98; ecf-cell 49; capability-artifact 48; capability-profile 43; process-io-document 31; process-io-service_result 20; process-io-decision 6 |
| By form | report 4,028; document 1,470; feed 420; dashboard 53 |
| Proposed class | internal 5,818; pii 105; pci 48; confidential 0 |

## 4. What this CR deliberately does not do

- No promotion to `corroborated`: producing sources live in sibling catalogues (business-processes, business-capabilities) which gates never resolve at gate time (FOUNDATIONS D-6/D-9); corroboration is asserted per record when its source artifact is verified.
- No promotion to `reviewed`/`canonical`: the `reviewed` stage is steward review and `canonical` requires a landing CR per tranche (D-4). Admission of the queue proceeds in tranches (by origin: process-deliverables first, then data-products/event-streams/metrics, then capability/ecf/io), each its own landing CR with per-record evidence.
- No CATALOG.yaml change: regenerated index diff is empty; the freshness gate passes unchanged.

## 5. Out of scope

- Admitting any record to `entities/v1-alpha/` (canonical).
- Editing the discovery queue itself or the vendored class registry.
- Cross-catalogue coordination with information-classes (CR-IA-CAT-05 planned note).

## 6. Acceptance criteria

1. `contributions/discovery/admission-triage-2026-12-04.md` committed with the counts in section 3.
2. This CR registered in `change-requests/README.md`.
3. All catalogue gates print `Findings: 0` (parse, pointer, posture, CATALOG freshness + strict index, schema, documentation, crosswalk) and the authorship gate is CONFORMANT.
4. CATALOG.yaml byte-identical to main (no admissions).
