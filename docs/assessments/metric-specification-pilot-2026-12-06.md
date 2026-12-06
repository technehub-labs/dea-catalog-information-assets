# CR-38 Pilot: Metric Specification Reference

**Assessment date:** 2026-12-06  
**Pilot package:** `dea:information-asset-metric-measure-3-d-secure-pass-rate`  
**Storage family:** `metric`  
**Related inventory:** [Entity Package Inventory and Pilot Baseline](./entity-package-inventory-pilot-2026-12-06.md)

## 1. Pilot question

Can an optional package component improve the discoverability and safe use of an Information Asset when its technical specification is owned by a separate canonical catalogue?

The test is deliberately narrow: provide a navigable specification reference without copying upstream metric semantics into the Information Asset package.

## 2. Source verification

The Information Asset's evidence identifier resolves to the canonical Metric record:

- Repository: `technehub-labs/dea-catalog-metrics`
- Path: `entities/v1-alpha/0-9/dea:metric-3-d-secure-pass-rate/dea:metric-3-d-secure-pass-rate.yaml`
- Canonical source ID: `dea:metric-3-d-secure-pass-rate`
- Source version: `1.1.0`
- Source lifecycle: `admitted`
- Source change: `CR-MET-025`
- Observed source update: 2026-12-06

The source YAML carries the metric formula, input names, unit semantics, directionality, classifications, measurement nature and quality metadata. These are owned by the Metric catalogue and are not replicated in the Information Asset package.

### Source documentation discrepancy

The upstream Metric README still labels the record a “Candidate Performance Metric”, while the canonical YAML states `lifecycle_status: admitted` and records admission under CR-MET-025. The pilot pointer therefore links directly to the canonical YAML and records the discrepancy. It does not edit or reinterpret the upstream README.

The source's `source_credit` field is not treated as a repository or content licence. Rights status for the linked source remains not assessed by this package component.

## 3. Pilot implementation

Created the optional component:

`entities/v1-alpha/metric/m/dea:information-asset-metric-measure-3-d-secure-pass-rate/specification/README.md`

It provides:
- associated Information Asset identity;
- component purpose and status;
- source repository, exact path and canonical ID;
- source version and lifecycle state;
- point-in-time verification date;
- explicit authority boundary and maintenance rule;
- explicit unknown states for source owner/maintainer and licence;
- the upstream README/YAML discrepancy.

The entity root README links to the local specification reference and the authoritative upstream YAML. The package `references/README.md` also identifies the external specification. The local page does not duplicate the metric formula or other source-owned semantics.

## 4. Metadata applicability result

| Metadata field | Pilot classification | Reason |
|---|---|---|
| Associated canonical Information Asset ID | Required | Establishes package association |
| Component type and purpose | Required | Makes the component's role unambiguous |
| Source canonical ID | Required for a source pointer | Stable identity of the external authority |
| Source repository and exact path/URI | Required for a source pointer | Enables resolution and verification |
| Source version and lifecycle | Conditionally required | Required when exposed by the authoritative source |
| Verification state/date | Required for a verified pointer | Makes the assertion time-bounded |
| Source author/maintainer | Conditional; otherwise unknown | Record only if the source identifies one |
| Licence/redistribution status | Conditional; otherwise not assessed | Do not infer from source-credit wording |
| Related canonical IDs/predicates | Conditional | Include only when explicitly asserted |
| Additional explanatory commentary | Optional | Must not duplicate or redefine canonical semantics |

This is a pilot outcome for a specification-reference artefact, not a universal metadata schema for every component type.

## 5. Navigation and authority checks

- The entity root README remains on the CR-IA-CAT-14 12-section contract; no heading was added, removed or reordered.
- The specification page is linked from the root README.
- The references index links to the upstream canonical Metric YAML and the local specification page.
- The canonical Information Asset YAML, evidence reference, identity, relationships and lifecycle are unchanged.
- No package manifest or generated catalogue/discovery projection is introduced.

## 6. Pilot conclusion

The `specification/` component is justified in this case because the Information Asset represents a report whose metric definition is owned by a separate canonical Metric catalogue. A small navigation page improves resolution, records source status and discrepancy, and prevents the Information Asset package from copying or silently owning the metric definition.

This result does **not** justify creating `specification/` for every metric-family package. The admission rule should remain conditional on an independently governed specification that is material to interpreting or consuming the Information Asset.

The pilot supports a type-sensitive convention:
- a specification pointer may be useful when a separate canonical source owns the technical contract;
- a local explanatory copy is not justified when it would duplicate a live authoritative source;
- missing metadata is explicitly stated, not guessed.

## 7. Boundaries and next work

This pilot changes package documentation only. It does not correct the bare-ID `evidence.sources.reference` in the canonical Information Asset YAML; that correction requires a separate evidence/provenance CR. It also does not correct the upstream Metric README discrepancy, which belongs to the Metric catalogue.

Next CR-38 work should test the metadata and navigation rules against the process, capability and ungrounded pilot outcomes, then consolidate the package standard and templates. Validator work should follow only after the conventions are stable.
