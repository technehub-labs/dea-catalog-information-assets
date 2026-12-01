# Changelog

All notable changes to this catalog are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### `CR-IA-CAT-08` — ABE recheck (2 forecasts admitted)

Rechecked the 5 REVIEW and 59 DEFER entries left by CR-IA-CAT-07 against the live org catalogues: 2 qualify (Market Forecast, Sales Forecast — report form, evidenced by the canonical Forecast business object `objects:object-forecast-um3az3`), 13 remain deferred (no org-verifiable producing artifact, D-9), 49 rejected (specifications and structural containers). IA catalog 56 -> 58 canonical.


### `CR-IA-CAT-07` — ABE-derived population (31 gated candidates)

31 canonical InformationAsset records admitted from the ABE-to-Entity mapping document after entry-by-entry gating against FOUNDATIONS admission rules (357 ABEs: 31 qualify / 5 review / 59 defer / 254 reject / 8 duplicates). 28 report-form and 3 document-form assets (bills), each with a maps-to classification binding (internal/pii/pci/confidential, kind related per CR-IA-CAT-02 D-6) and evidence citing the mapping document plus business-objects cross-references. IA catalog 25 -> 56 canonical.


### `CR-IA-CAT-06` — process-IO bridge batch (domain deliverables)

14 domain-level deliverable assets derived from the complete L2 IO backfill (CR-BP-220): 60 information-typed outputs deduplicated by (ECF domain, output type) into 14 aggregate assets, each carrying produces edges from its producing process records. IA catalog 11 -> 25 canonical. Dedup rule recorded; refinement tranches can split aggregates into finer-grained named assets.


### `CR-IA-CAT-05` — process-IO bridge (first operational assets)

4 canonical InformationAsset records derived from the EXT-12 pilot IO declarations (reports/documents/feed), each carrying the declaring process record as evidence and produces/consumes assertions onto canonical process/actor ids - the first operational (non-meta) assets and the first process->asset edges in the ecosystem. IO backfill plan: domain tranches over the remaining 144 L2 records. CATALOG.yaml: 11 canonical.


### Added

- Catalog bootstrapped from `dea-metaframework/tools/catalog-repo-template/`
  (TEMPLATE_VERSION 0.1.0). Authored under CR-CATALOG-STRUCT-06b.
- `CR-IA-CAT-01` — catalogue foundation: hybrid metamodel pointer (identity +
  allocation blocks, pinned to OpenDEAM v0.8.0 for `dea:entity-information-asset`),
  `dependencies.yaml` upstream pins (metamodel 1.0.0, root model v0.8.0,
  metaframework v2.6.0, information-classes + business-capabilities catalogs),
  catalogue gates 1–3 (parse, pointer, record posture) wired into
  `validate-catalogue.yml`, README catalogue contract, CONTRIBUTING.
  No records admitted (methodology-first; population gated on CR-IA-CAT-04).
- `CR-IA-CAT-02` — entity schema adoption: `schemas/entity.schema.json` (metamodel v1.0.0 projection +
  evidence/provenance/governance instance layer), vendored relationship-instance contract, valid/invalid
  fixtures, Gate 5 (check_schema.py) wired into CI. No records admitted.
- `CR-IA-CAT-03` — FOUNDATIONS (cardinal scope, exclusions, admission ladder, D-1..D-9 register) and
  record documentation standard (six-section per-record README contract) with Gate 6 wired. No records
  admitted.
- `CR-IA-CAT-04` — initial population: 7 canonical Information Asset records admitted from org-verifiable
  producing sources (capability catalog integrity report, discovery views, readiness record, submittal
  review, map visuals; metamodel conformance report, explorer graph), each carrying a `dea:maps-to`
  classification binding into canonical Information Class ids (first bound objects in the ecosystem);
  Gate 7 (check_crosswalk.py) + vendored information-class registry. CATALOG.yaml regenerated (7 entities).
