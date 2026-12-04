# Admission triage of the discovery queue (2026-12-04)

Queue: `contributions/discovery/candidates-full-2026-12-01.yaml` (CR-IA-CAT-09 intake).
Method: machine re-validation of every candidate against the admission criteria in
`docs/FOUNDATIONS.md` D-4/D-9 — id form (`dea:information-asset-*`), closed-vocabulary
`consumption_form`, cited evidence source, duplicate/canonical-collision check — plus a
proposed `maps-to` classification per the CR-IA-CAT-07 gating rule (party/customer-derived
-> pii; billing/payment-derived -> pci; competitor/security intelligence -> confidential; else internal).

## Verdicts

- qualify (machine criteria pass; steward review + landing CR still required): 5971
- reject: 0

## Qualify by origin

| Origin | Count |
|---|---|
| `capability-artifact` | 48 |
| `capability-profile` | 43 |
| `data-product` | 1352 |
| `ecf-cell` | 49 |
| `event-stream` | 400 |
| `metric-measure` | 200 |
| `process-deliverable` | 3724 |
| `process-io-decision` | 6 |
| `process-io-document` | 31 |
| `process-io-information` | 98 |
| `process-io-service_result` | 20 |

## Qualify by consumption form

- report: 4028
- document: 1470
- feed: 420
- dashboard: 53

## Proposed classification bindings

- dea:information-class-pii: 105
- dea:information-class-pci: 48
- dea:information-class-confidential: 0
- dea:information-class-internal: 5818

## Not done here (honest scope)

No record is promoted to `corroborated`/`reviewed`/`canonical` by this triage: source
corroboration targets live in sibling catalogues (not resolved at gate time, per FOUNDATIONS),
and the `reviewed` stage is steward review. Admission proceeds per tranche via landing CRs;
CATALOG.yaml is unchanged (58 canonical).
