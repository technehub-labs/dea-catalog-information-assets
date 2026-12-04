# Change Requests: dea-catalog-information-assets

This index tracks every change request that lands on this repository. Landed CRs are immutable; corrections are recorded by later CRs and noted here.

| CR | Title | Status | Notes |
|----|-------|--------|-------|
| [CR-IA-CAT-01](CR-IA-CAT-01-catalogue-foundation.md) | Information Asset catalogue foundation (methodology-first bring-up) | Landed (this PR) | Hybrid pointer pinned to OpenDEAM v0.8.0; dependency manifest; gates 1–3; README contract. No records admitted. |
| [CR-IA-CAT-02](CR-IA-CAT-02-entity-schema-adoption.md) | Entity schema adoption (metamodel projection + catalogue-instance layer) | Landed (this PR) | Projection + instance layer + vendored relationship-instance contract + fixtures; Gate 5 wired. |
| [CR-IA-CAT-03](CR-IA-CAT-03-foundations-record-standard.md) | FOUNDATIONS and record documentation standard | Landed (this PR) | D-1..D-9 register; four-stage admission ladder; six-section README contract; Gate 6 wired. |
| [CR-IA-CAT-04](CR-IA-CAT-04-initial-population.md) | Initial population (seed records with classification crosswalks) | Landed (this PR) | 7 canonical records from org-verifiable artifacts; 7 maps-to bindings (1 confidential, 6 internal); Gate 7 + vendored class registry. |
| [CR-IA-CAT-05](CR-IA-CAT-05-process-io-bridge.md) | Process-IO bridge (first operational assets) | Landed (this PR) | 4 assets derived one-for-one from the EXT-12 pilot IO declarations, each with produces/consumes onto the declaring process id; the catalog's first operational (non-meta) assets. IO backfill plan for the remaining 144 L2 records recorded (domain tranches). |
| [CR-IA-CAT-06](CR-IA-CAT-06-io-bridge-batch.md) | Process-IO bridge batch (domain deliverables) | Landed (this PR) | 14 domain-level assets from the complete L2 backfill (60 information-typed outputs -> 14 domain/type aggregates, 60 produces edges). IA catalog 11 -> 25 canonical. Dedup by (domain, type); refinement tranches can split aggregates. |
| [CR-IA-CAT-07](CR-IA-CAT-07-abe-derived-population.md) | ABE-derived population (31 gated candidates from the ABE-to-Entity mapping) | Landed (this PR) | Gated 357 ABEs: 31 qualify / 5 review / 59 defer / 254 reject / 8 dup. Catalogue 25 -> 56 canonical. |
| [CR-IA-CAT-08](CR-IA-CAT-08-abe-recheck.md) | ABE recheck of REVIEW/DEFER entries (2 forecasts admitted) | Landed (this PR) | 64 rechecked: 2 qualify / 13 still defer / 49 reject. Catalogue 56 -> 58 canonical. |
| [CR-IA-CAT-09](CR-IA-CAT-09-discovery-intake.md) | Discovery intake (5,971-candidate queue in contributions/discovery/) | Landed (this PR) | Full coverage: 3,724 processes, 43 capabilities, 49 ECF cells, 2,000 data/stream/metric candidates. No records admitted. |
| [CR-IA-CAT-10](CR-IA-CAT-10-admission-initiation.md) | Admission initiation: triage of the CR-IA-CAT-09 discovery queue (5,971 qualify / 0 reject; no admissions) | Proposed (this PR) | Machine re-validation + proposed maps-to bindings committed as `contributions/discovery/admission-triage-2026-12-04.md`; CATALOG.yaml unchanged (58 canonical). Tranche landing CRs follow. |
| [CR-IA-CAT-11](CR-IA-CAT-11-sharded-entities-layout.md) | Sharded entities layout (`entities/v1-alpha/<shard>/<id>/`, metrics CR-MET-024 convention) | Proposed (this PR) | 58 records moved into first-char shards; regenerator shard-aware; CATALOG.yaml paths regenerated; stays under GitHub's 999-entry-per-folder rendering limit at full queue scale. |
| [CR-IA-CAT-12](CR-IA-CAT-12-grounding-based-layout.md) | Grounding-based entities layout (`process/<domain>-<stage>/`, `ungrounded/<first-char>/`) | Proposed (this PR) | Supersedes CR-IA-CAT-11 shards: 14 deliverables under process ECF cells, 44 under ungrounded; regenerator/checker depth-agnostic; CATALOG.yaml paths regenerated (58 canonical). Stays under the 999-entry limit at full queue scale. |
| [CR-IA-CAT-13](CR-IA-CAT-13-documentation-assessment.md) | Canonical Information Asset documentation assessment (58/58 records, 12 dimensions) | Proposed (this PR) | Report at `docs/assessments/information-asset-documentation-assessment-2026-12-04.md`; register at `contributions/assessment/documentation-assessment-2026-12-04.yaml`. No record/relationship/classification change; CATALOG.yaml entity entries unchanged. Feeds CR-IA-CAT-14. |
| [CR-IA-CAT-14](CR-IA-CAT-14-enriched-readme-standard.md) | Enriched 12-section README standard + migration of all 58 canonical READMEs + extended Gate 6 validator | Proposed (this PR) | `docs/RECORD-STANDARD.md` + `docs/RECORD-TEMPLATE.md` updated; 58/58 READMEs migrated and passing; report at `docs/assessments/readme-migration-2026-12-04.md`. No canonical YAML/relationship/classification change. |
| [CR-IA-CAT-15](CR-IA-CAT-15-tranche-1-admission.md) | Admission tranche 1: 27 process-deliverable assets, ECF cell pr-operate (58 -> 85 canonical) | Proposed (this PR) | Records under `entities/v1-alpha/process/pr-operate/` with produces + maps-to bindings (21 pii / 6 internal) and full CR-IA-CAT-14 packages; manifest at `contributions/discovery/tranche-01-admitted-2026-12-04.yaml`. |
| [CR-IA-CAT-16](CR-IA-CAT-16-tranche-2-admission.md) | Admission tranche 2: 27 process-deliverable assets, ECF cell pr-retire (85 -> 112 canonical) | Proposed (this PR) | Same shape as CR-IA-CAT-15; manifest at `contributions/discovery/tranche-02-admitted-2026-12-04.yaml`; 9 pii / 18 internal. |
| [CR-IA-CAT-18](CR-IA-CAT-18-tranche-4-admission.md) | Admission tranche 4: 52 process-deliverable assets, ECF cell pr-conceive (112 -> 164 canonical) | Proposed (this PR) | Same pipeline as tranches 1-3; manifest at `contributions/discovery/tranche-04-admitted-2026-12-04.yaml`; 9 pii / 43 internal. |
| [CR-IA-CAT-20](CR-IA-CAT-20-tranche-6-admission.md) | Admission tranche 6: 77 process-deliverable assets, ECF cell pr-design (164 -> 241 canonical) | Proposed (this PR) | Same pipeline as tranches 1-5; manifest at `contributions/discovery/tranche-06-admitted-2026-12-04.yaml`; 4 pii / 73 internal. |
| [CR-IA-CAT-21](CR-IA-CAT-21-tranche-7-admission.md) | Admission tranche 7: 27 process-deliverable assets, ECF cell pr-improve (completes pr-* domain; 164 -> 191 canonical) | Proposed (this PR) | Same pipeline as tranches 1-6; manifest at `contributions/discovery/tranche-07-admitted-2026-12-04.yaml`; 9 pii / 18 internal. |
| CR-IA-CAT-05 | Cross-catalogue coordination | Planned | Information-classes crosswalk inbox entries citing CR-IA-CAT-04; capabilities U-2 unblock note. |

## Numbering

Series tag `CR-IA-CAT-NN`, numbered sequentially from 01. Cross-repo CRs that touch this repository are recorded here with their home-repo identifier.

## Related upstream

- Metamodel: [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) — entity `dea:InformationAsset`, lifecycle backfill CR-MET-014.
- Root model: [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework) — allocation `dea:entity-information-asset` (enters at v0.6.0; pinned v0.8.0).
- Classification target: [dea-catalog-information-classes](https://github.com/technehub-labs/dea-catalog-information-classes) — CR-IC-CAT-05 two-sided crosswalk contract.
