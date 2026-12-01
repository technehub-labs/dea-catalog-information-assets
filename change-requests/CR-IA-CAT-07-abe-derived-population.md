# CR-IA-CAT-07: ABE-Derived Information Asset Population

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-07 |
| **Title** | ABE-derived population: 31 gated candidates from the ABE-to-Entity mapping |
| **Status** | Landed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalog bring-up (unblocks capabilities U-2) |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-01 |
| **Depends on** | CR-IA-CAT-01, CR-IA-CAT-02, CR-IA-CAT-03, CR-IA-CAT-04, CR-IA-CAT-05, CR-IA-CAT-06 |
| **Trigger** | Review of the ABE-to-Entity mapping document (1,959 rows, 357 distinct ABEs) as a candidate ingestion source for this catalogue. |

## 1. Executive summary

The ABE-to-Entity mapping was gated entry-by-entry against the admission rules in `docs/FOUNDATIONS.md` (consumable form D-7, producing source D-9, classification considered, id form) using the ABE name (minus the ` ABE` suffix) and description, cross-validated against the live org catalogues (business-objects 74 canonical, business-capabilities 40, information-classes 8, business-processes 3,722). Outcome: **31 qualify**, 5 need steward review, 59 defer (no verifiable producing source yet), 254 are structural containers that belong to the business-objects / data-entities catalogues (not information assets), 8 are duplicates in the source file.

This CR admits the 31 qualifiers as canonical records, each with a `dea:maps-to` classification binding. Catalogue goes 25 -> 56 canonical.

## 2. Admission analysis (gating method)

| Verdict | Count | Rule applied |
|---|---:|---|
| QUALIFY | 31 | Name/description denote a consumption-ready form from the closed `consumption_form` vocabulary (`report`/`document` here) AND a mapped entity row exists (evidence) |
| REVIEW | 5 | Measurement-ish name but structural/mixed description (specs/roles) — steward decision at the `reviewed` ladder stage; not admitted by this CR |
| DEFER | 59 | No mapped entity -> no org-verifiable producing source (D-9, honest absence); may be admitted by a later CR once a source exists |
| REJECT | 254 | Structural containers (roles, orders, specs, segments, resources, agreements…) — business-object / data-entity territory per FOUNDATIONS §2, not information assets |
| DUPLICATE | 8 | Repeated ABE rows in the source file (ids 341-357 duplicate 340-348) |

Forms admitted: document: 3, report: 28. Classification proposals: `dea:information-class-confidential`: 3, `dea:information-class-internal`: 19, `dea:information-class-pci`: 4, `dea:information-class-pii`: 5.

## 3. Admitted records (annex)

All records land under `entities/v1-alpha/<id>/<id>.yaml` + per-record `README.md` per the record standard (CR-IA-CAT-03). Ladder: candidate + corroborated asserted 2026-12-01; reviewed + canonical asserted at landing.

| Record id | Name | consumption_form | maps-to class | Evidence |
|---|---|---|---|---|
| `dea:information-asset-market-domain-competitor` | Competitor | report | `dea:information-class-confidential` | abe_id 3; mapping doc |
| `dea:information-asset-competitor-abe-competitor-intelligence` | Competitor Intelligence | report | `dea:information-class-confidential` | abe_id 4; mapping doc |
| `dea:information-asset-market-domain-marketing-performance` | Marketing Performance | report | `dea:information-class-internal` | abe_id 8; mapping doc |
| `dea:information-asset-market-domain-market-statistics` | Market Statistics | report | `dea:information-class-internal` | abe_id 10; mapping doc |
| `dea:information-asset-customer-domain-customer-bill` | Customer Bill | document | `dea:information-class-pii` | abe_id 25; mapping doc |
| `dea:information-asset-customer-bill-abe-customer-billing-statistic` | Customer Billing Statistic | report | `dea:information-class-pci` | abe_id 26; mapping doc |
| `dea:information-asset-customer-domain-customer-statistic` | Customer Statistic | report | `dea:information-class-pii` | abe_id 33; mapping doc |
| `dea:information-asset-service-domain-service-performance` | Service Performance | report | `dea:information-class-internal` | abe_id 91; mapping doc |
| `dea:information-asset-logical-resource-abe-ai-model` | AI Model | report | `dea:information-class-confidential` | abe_id 115; mapping doc |
| `dea:information-asset-management-information-abe-performance-info` | Performance Info | report | `dea:information-class-internal` | abe_id 121; mapping doc |
| `dea:information-asset-management-information-abe-resource-statistical` | Resource Statistical | report | `dea:information-class-internal` | abe_id 123; mapping doc |
| `dea:information-asset-management-information-abe-service-statistical-info` | Service Statistical Info | report | `dea:information-class-internal` | abe_id 126; mapping doc |
| `dea:information-asset-logical-resource-abe-statistics` | Statistics | report | `dea:information-class-internal` | abe_id 137; mapping doc |
| `dea:information-asset-resource-domain-resource-performance` | Resource Performance | report | `dea:information-class-internal` | abe_id 161; mapping doc |
| `dea:information-asset-business-partner-domain-business-partner-bill` | Business Partner Bill | document | `dea:information-class-pci` | abe_id 182; mapping doc |
| `dea:information-asset-business-partner-domain-business-partner-problem` | Business Partner Problem | report | `dea:information-class-internal` | abe_id 187; mapping doc |
| `dea:information-asset-business-partner-domain-business-partner-statistic` | Business Partner Statistic | report | `dea:information-class-pci` | abe_id 190; mapping doc |
| `dea:information-asset-revenue-assurance-abe-ra-assessment` | RA Assessment | report | `dea:information-class-internal` | abe_id 202; mapping doc |
| `dea:information-asset-revenue-assurance-abe-ra-key-performance-indicator` | RA Key Performance Indicator | report | `dea:information-class-pii` | abe_id 204; mapping doc |
| `dea:information-asset-anomaly-abe-anomaly-entity` | Anomaly Entity | report | `dea:information-class-internal` | abe_id 242; mapping doc |
| `dea:information-asset-patterns-domain-trouble-ticket` | Trouble Ticket | report | `dea:information-class-internal` | abe_id 252; mapping doc |
| `dea:information-asset-patterns-domain-performance` | Performance | report | `dea:information-class-internal` | abe_id 290; mapping doc |
| `dea:information-asset-performance-abe-performance-monitoring` | Performance Monitoring | report | `dea:information-class-internal` | abe_id 291; mapping doc |
| `dea:information-asset-performance-monitoring-abe-performance-collection` | Performance Collection | report | `dea:information-class-internal` | abe_id 292; mapping doc |
| `dea:information-asset-performance-monitoring-abe-performance-production` | Performance Production | report | `dea:information-class-internal` | abe_id 293; mapping doc |
| `dea:information-asset-performance-abe-performance-threshold` | Performance Threshold | report | `dea:information-class-internal` | abe_id 294; mapping doc |
| `dea:information-asset-performance-abe-performance-category` | Performance Category | report | `dea:information-class-internal` | abe_id 296; mapping doc |
| `dea:information-asset-metric-abe-metric-measure` | Metric Measure | report | `dea:information-class-internal` | abe_id 305; mapping doc |
| `dea:information-asset-party-abe-party-demographic` | Party Demographic | report | `dea:information-class-pii` | abe_id 326; mapping doc |
| `dea:information-asset-shared-domain-party-bill` | Party Bill | document | `dea:information-class-pii` | abe_id 333; mapping doc |
| `dea:information-asset-party-bill-abe-party-billing-statistic` | Party Billing Statistic | report | `dea:information-class-pci` | abe_id 334; mapping doc |

## 4. Classification bindings

Every record asserts one `maps-to` instance (Gate 7): `dea:information-class-confidential`: 3, `dea:information-class-internal`: 19, `dea:information-class-pci`: 4, `dea:information-class-pii`: 5. As in CR-IA-CAT-04, bindings carry `mapping.kind: related` with an explicit rationale until the metamodel registers a `classification` kind (CR-IA-CAT-02 D-6; metamodel follow-up candidate). Proposals are steward-confirmed at review: party/customer/person-derived assets -> `pii`, billing/payment-derived -> `pci`, competitor/security intelligence -> `confidential`, remainder -> `internal`.

## 5. Scope

### In scope

1. 31 record subtrees under `entities/v1-alpha/dea:information-asset-*/` (record YAML + six-section README each).
2. `CATALOG.yaml` regenerated in the same PR (25 -> 56 canonical).
3. Register row in `change-requests/README.md`; README status section; FOUNDATIONS roadmap row; CHANGELOG.

### Out of scope

1. The 5 REVIEW and 59 DEFER entries (later CRs; DEFER entries need a verifiable producing source first, D-9).
2. Any `derived-from` lineage assertion (data-entities catalogue unpopulated; absence is honest).
3. IC-side crosswalk inbox coordination (`dea-catalog-information-classes` — CR-IA-CAT-05 pattern).
4. Changes to the business-objects catalogue or the source mapping document itself.
5. Capabilities-side consumption of the new ids (capabilities' own CR).

## 6. Acceptance criteria

1. All 31 records pass Gate 5 (schema), Gate 6 (documentation standard), Gate 7 (crosswalk).
2. `CATALOG.yaml` counts after regeneration: entities 56, canonical 56, open_change_requests 0.
3. Every maps-to target is in the vendored class registry; every binding carries mapping/rationale/provenance.
4. Authorship gate: all authorship-bearing fields carry allowlisted values (AUT-001..003).
5. CI steps green (validate-catalogue, validate-authorship, validate-allocation).

## 7. NOT-list

1. No schema or vocabulary changes; no `consumption_form` widening (`other` not used).
2. No records beyond the 31 admitted; further admissions require a CR.
3. No remote resolution in any gate.
4. No classification except via `maps-to` instances.
5. No edits to `CATALOG.yaml` by hand — regenerator only.
