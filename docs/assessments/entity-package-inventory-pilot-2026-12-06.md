# Entity Package Inventory and Pilot Baseline (CR-IA-CAT-38)

**Assessment date:** 2026-12-06  
**Repository baseline:** `main` at the current tree snapshot used for this assessment  
**Scope:** canonical Information Asset packages under `entities/v1-alpha/`  
**Method:** recursive Git tree census; package directories identified from canonical YAML record paths. This is a structural inventory, not semantic certification of record content.

## 1. Executive findings

The repository contains **4,198 canonical YAML records in 4,198 distinct package directories**. All four storage families are present. The mandatory CR-IA-CAT-14 package baseline is complete across the census: every package contains its canonical YAML, root `README.md`, `evidence/README.md` and `references/README.md`.

The initial pre-pilot census found no optional CR-38 components. PR #49 subsequently admitted one evidence-backed `specification/` source-pointer component for the 3 D Secure Pass Rate metric package. The current-main remeasurement and validator result are recorded in §2.1 below. This remains a targeted enrichment, not a mass conversion of existing supporting artefacts.

## 2. Structural census

| Storage family | Canonical packages |
|---|---:|
| `process` | 3,814 |
| `capability` | 140 |
| `metric` | 200 |
| `ungrounded` | 44 |
| **Total** | **4,198** |

| Package component | Packages present | Coverage |
|---|---:|---:|
| Canonical YAML | 4,198 | 100% |
| Root `README.md` | 4,198 | 100% |
| `evidence/README.md` | 4,198 | 100% |
| `references/README.md` | 4,198 | 100% |

### Initial optional component directory census (before PR #49)

| Optional component | Packages containing it |
|---|---:|
| `specification/` | 0 |
| `usage/` | 0 |
| `examples/` | 0 |
| `diagrams/` | 0 |
| `governance/` | 0 |
| `evidence/sources/` | 0 |

**Interpretation:** this is the pre-pilot snapshot, before PR #49 admitted the metric specification pointer. Zero optional directories at that point was not a conformance failure: CR-IA-CAT-14 treats optional components as optional and prohibits empty placeholders. The current-main post-pilot counts are reported in §2.1. Neither census establishes that source artefacts do not exist elsewhere; that requires source-system and upstream-repository review.

Exactly one package contains an additional package-local component file beyond the four baseline files: `specification/README.md` in the 3 D Secure Pass Rate package. No other package-local additions were found in the current tree.


### Current-main remeasurement after PR #49 and PR #50

The following remeasurement supersedes the pre-pilot optional-component counts above. It was taken from the merged `main` tree at commit `ba5525a9f8273407ce8a4c98e8c91580c30b9284` (PR #50 merge, 2026-12-06). The recursive tree census identified 4,198 canonical package YAML files and 4,198 distinct package roots.

| Check | Result |
|---|---:|
| Canonical package count | 4,198 |
| Packages with root README | 4,198 (100%) |
| Packages with evidence README | 4,198 (100%) |
| Packages with references README | 4,198 (100%) |
| Packages with `specification/` | 1 |
| Packages with `usage/`, `examples/`, `diagrams/`, `governance/` | 0 |
| Packages with `evidence/sources/` | 0 |

The metric specification pointer is the sole optional component and remains a link to the upstream canonical Metric YAML; it does not reproduce the formula or other metric semantics.

PR #50's `validate-catalogue` run completed successfully. Its entity-package gate reported **4,198 packages, zero findings**; all five validator regression tests passed. The same workflow also completed the existing catalogue, schema, documentation, classification crosswalk and discovery freshness/fidelity checks successfully. Discovery validation reported 4,198 entries and 8,045 relationships. This is evidence of deterministic structural conformance on the tested PR tree, not semantic certification of all packages.

The four-family pilot dispositions remain: one metric source pointer admitted; process, capability and ungrounded candidates did not justify optional package components on the evidence inspected. The one-per-family sample is not a prevalence study and does not justify blanket migration.

The seven-record targeted expansion and its source-verification dispositions are documented in [Targeted Entity Package Pilot Expansion](entity-package-pilot-expansion-2026-12-06.md). It supplements the four-family pilot below and does not change the census or establish population-wide prevalence.

## 3. Existing assessment evidence

The prior CR-IA-CAT-13 assessment and CR-IA-CAT-14 migration report remain useful historical evidence, but their baseline was 58 records and predates the current 4,198-record population. They must not be extrapolated as if they assessed the present population.

The prior assessment identified recurring information gaps in the earlier 58-record cohort: business relevance, scope, consumer guidance, decision relevance and quality/limitations. It also recorded that optional directories were absent in that cohort. These are pilot hypotheses, not current 4,198-record prevalence claims.

## 4. Representative pilot candidates

The following four candidates provide one initial package from each storage family. Selection is provisional pending the pilot's source and content verification. The pilot must not infer that a family is homogeneous from one example.

| Family | Candidate | Declared form | Initial pattern to test |
|---|---|---|---|
| `process` | `dea:information-asset-process-deliverable-ao-activate-bsjbfc` | report | Process-output evidence, declared `produces` relationship, and evidence navigation |
| `capability` | `dea:information-asset-capability-artifact-business-capability-documentation-standard` | document | Normative upstream standard as the asset's source; distinguish source document from supporting package material |
| `metric` | `dea:information-asset-metric-measure-3-d-secure-pass-rate` | report | Resolved canonical Metric source; formula, unit, directionality and quality metadata; source-reference convention |
| `ungrounded` | `dea:information-asset-acquisition-channel-design` | document | Process-derived evidence with explicit classification deferral and relationship interpretation requiring verification |

### Initial source-verification findings

The four source checks below are a first-pass pilot, not a semantic approval of the records.

| Family | Source inspection | Pilot disposition |
|---|---|---|
| `process` | The cited Business Process source exists and resolves to `processes:activity-ao-activate-bsjbfc`. It is an L3 Activity with `lifecycle_status: candidate`; it carries `business_purpose`, `practical_context` and a `worked_example`. Its declared output is a contribution to the parent process outcome, not a separately specified report contract. | Source is useful for process context, but does not establish report structure, access method or consumer instructions. No `specification/` or `usage/` component is justified on current evidence. Preserve the source lifecycle state in any future reference metadata. |
| `capability` | The cited `docs/BUSINESS-CAPABILITY-DOCUMENTATION-STANDARD.md` exists and identifies itself as normative under CR-DEA-BC-41. The asset is the standard document itself, not a derivative capability-map view. | The authoritative source is already the asset. A second local specification or usage document would duplicate it; no optional component is justified. |
| `metric` | The identifier resolves to `technehub-labs/dea-catalog-metrics:entities/v1-alpha/0-9/dea:metric-3-d-secure-pass-rate/dea:metric-3-d-secure-pass-rate.yaml`. The canonical Metric is version `1.1.0`, lifecycle `admitted`, with a formula, percent unit, directionality, classifications and quality metadata. Its upstream README still labels it a “Candidate Performance Metric”, which conflicts with the canonical YAML lifecycle. | Strong candidate for a `specification/` navigation page that points to the upstream canonical YAML without copying its formula or creating a second specification. The Information Asset's current evidence reference is only the bare identifier `dea:metric-3-d-secure-pass-rate`, not the required `owner/repo:path` form. Correcting that canonical evidence reference is outside CR-38 and needs a separate change. Link directly to the upstream YAML, not the stale README, in any pilot pointer. |
| `ungrounded` | The cited producing process exists and declares output `out-channel-design`, “Built and validated customer acquisition channel design”, with consumer “Operate-stage channel management”. The asserted consuming process `processes:process-pr-operate-bbe384` also resolves, but its current `inputs` do not name this Information Asset or the channel design; both source process records have candidate lifecycle status. | The producing source supports the output context, but the consuming assertion is not corroborated by the inspected input declaration. Do not author a usage guide that presents this consumption as confirmed. Raise the relationship/evidence question separately; no optional component is justified yet. |

**Cross-cutting result:** the four samples show why the presence of a source reference is not equivalent to source sufficiency. The metric record demonstrates a concrete specification source; the other samples currently gain more from accurate source navigation and explicit gap states than from additional package files. No canonical record or relationship was changed during this assessment.

## 5. Pilot protocol

For each candidate, record the following in a separate pilot worksheet or report:

1. **Canonical integrity:** compare folder ID, YAML ID, name, type, consumption form, lifecycle and relationship instances. Canonical YAML remains authoritative.
2. **Source verification:** resolve every cited source to its authoritative repository/system and exact path or URI; record unavailable, ambiguous or access-restricted sources without substituting guesses.
3. **Existing material inventory:** identify source specifications, consumer instructions, examples, diagrams and governance artefacts outside the package. Record location, owner, version/date and rights constraints only when evidenced.
4. **Consumer-value test:** determine whether each potential component would materially improve understanding, use, interpretation or governance. Record “not justified” where no such value is demonstrated.
5. **Metadata test:** classify each proposed metadata field as required, conditionally required, optional or unknown/not documented for the artefact type. Never fabricate unknown values.
6. **Navigation test:** determine how retained artefacts would be discoverable from the 12-section package README and the relevant evidence/references index without changing section order.
7. **Semantic assurance:** steward/domain review must assess claims in diagrams, examples, specifications and usage guidance. Structural checks alone cannot certify correctness.
8. **Disposition:** retain existing source by reference, link to it, create a reviewed explanatory artefact, defer for evidence, or record no optional component justified. No blanket directory creation.

## 6. Pilot acceptance and outputs

The pilot is complete only when all four candidates have a recorded disposition and evidence trail, including at least one example where an optional component is justified (if source inspection supports one) and one where no optional component is justified. If no candidate supports a new artefact, expand the sample rather than fabricate examples.

Required outputs:
- completed four-family pilot worksheet/report;
- source-resolution and evidence gaps;
- proposed artefact metadata matrix with required/conditional/optional/unknown tiers;
- package navigation recommendations preserving the 12-section entity README;
- standard/template recommendations grounded in observed cases;
- validator requirements split between deterministic structural checks and human semantic assurance;
- explicit exceptions and a recommendation on whether a broader migration tranche is warranted.

## 7. Boundaries

This inventory and pilot do not modify canonical YAML, IDs, paths, relationships, schemas, lifecycle, ownership or classifications. They do not create optional directories, copy external source material, update generated `CATALOG.yaml` or `DISCOVERY.yaml`, or claim all 4,198 records have been semantically assessed.

The repository-level 13-section README (CR-IA-CAT-36) and the entity-level 12-section README contract (CR-IA-CAT-14) remain unchanged.
