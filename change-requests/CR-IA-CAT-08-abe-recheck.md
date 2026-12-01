# CR-IA-CAT-08: ABE Recheck — Deferred and Review Entries

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-08 |
| **Title** | Recheck of the 5 REVIEW and 59 DEFER ABE entries: 2 forecasts admitted |
| **Status** | Landed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalog bring-up (unblocks capabilities U-2) |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-01 |
| **Depends on** | CR-IA-CAT-07 |
| **Trigger** | Follow-up research pass over the entries CR-IA-CAT-07 left out: every REVIEW/DEFER ABE was re-tested for (a) consumable form and (b) an org-verifiable producing source in the live catalogues (business-objects, business-capabilities, business-processes, information-assets). |

## 1. Executive summary

All 64 outstanding entries were rechecked. Outcome: **2 qualify** (the two forecast ABEs, now backed by the canonical Forecast business object), **13 remain deferred** (consumable form likely but no org-verifiable producing artifact exists yet — D-9 honest absence), **49 rejected** (5 specifications, 44 structural containers/business-object territory, including parent ABEs whose consumable children were already admitted by CR-IA-CAT-07). Catalogue goes 56 -> 58 canonical.

## 2. Recheck method

1. Form test: name (minus ` ABE`) + description re-scored against the closed `consumption_form` vocabulary.
2. Source test: id-slug search of every token across `dea-catalog-business-objects` (74 canonical), `dea-catalog-business-capabilities` (40), `dea-catalog-business-processes` (3,722), and this catalogue's 56 records; only specific canonical ids count as evidence, generic token overlap does not.

## 3. Admitted records

| Record id | Name | consumption_form | maps-to class | Evidence |
|---|---|---|---|---|
| `dea:information-asset-market-domain-market-forecast` | Market Forecast | report | `dea:information-class-internal` | abe_id 9 mapping row + `objects:object-forecast-um3az3` |
| `dea:information-asset-sales-domain-sales-forecast` | Sales Forecast | report | `dea:information-class-confidential` | abe_id 15 mapping row + `objects:object-forecast-um3az3` |

## 4. Rejected in this recheck

- **5 former REVIEW entries** (abe 92, 93, 102, 295, 297): all `*Specification` entries — a spec is a structural template, not a consumable form.
- **44 former DEFER entries**: structural containers (lead/opportunity, usage, trouble, topology, accounts, assets, policies, privacy, loyalty, security, parent containers of already-admitted children, the unparseable UNNAMED row).

## 5. Still deferred (13)

abe 16, 37, 66, 96, 112, 168, 191, 228, 230, 231, 233, 234, 236 — report/document form likely (sales statistics, product performance, domain overviews, strategy plans, scenarios, EBITDA/cost/OPEX/income/revenue measures) but no org-verifiable producing artifact exists in any org catalogue today. Admissible by a later CR once such an artifact lands.

## 6. Scope

### In scope

1. Two record subtrees under `entities/v1-alpha/` (record + six-section README each).
2. `CATALOG.yaml` regenerated (56 -> 58 canonical); register row; README status; FOUNDATIONS roadmap row; CHANGELOG.

### Out of scope

1. The 13 still-deferred and 49 rejected entries.
2. Any `derived-from` lineage assertion (data-entities catalogue unpopulated).
3. IC-side crosswalk coordination (CR-IA-CAT-05 pattern).

## 7. Acceptance criteria

1. Both records pass Gates 5, 6, 7; all gates green locally and in CI.
2. `CATALOG.yaml` counts after regeneration: entities 58, canonical 58, open_change_requests 0.
3. Authorship gate conformant (AUT-001..003).

## 8. NOT-list

1. No schema/vocabulary changes.
2. No records beyond the two admitted.
3. No hand-edits to `CATALOG.yaml`.
