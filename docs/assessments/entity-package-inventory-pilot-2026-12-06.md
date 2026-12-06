# Entity Package Inventory and Pilot Baseline (CR-IA-CAT-38)

**Assessment date:** 2026-12-06  
**Repository baseline:** `main` at the current tree snapshot used for this assessment  
**Scope:** canonical Information Asset packages under `entities/v1-alpha/`  
**Method:** recursive Git tree census; package directories identified from canonical YAML record paths. This is a structural inventory, not semantic certification of record content.

## 1. Executive findings

The repository contains **4,198 canonical YAML records in 4,198 distinct package directories**. All four storage families are present. The mandatory CR-IA-CAT-14 package baseline is complete across the census: every package contains its canonical YAML, root `README.md`, `evidence/README.md` and `references/README.md`.

No package currently contains any of the CR-38 optional components inventoried below. This confirms that the next work is not a mass conversion of existing supporting artefacts. It is a targeted assessment of authoritative source availability, whether optional material would add real consumer value, and what the package conventions should require when such material exists.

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

### Optional component directory census

| Optional component | Packages containing it |
|---|---:|
| `specification/` | 0 |
| `usage/` | 0 |
| `examples/` | 0 |
| `diagrams/` | 0 |
| `governance/` | 0 |
| `evidence/sources/` | 0 |

**Interpretation:** zero optional directories is not a conformance failure. CR-IA-CAT-14 expressly treats these as optional and prohibits empty placeholders. The census does not establish that source artefacts do not exist elsewhere; that requires source-system and upstream-repository review.

4198 packages contain additional files beyond the four baseline package files in the tree snapshot. These require a follow-up classification pass to distinguish package-local retained material, nested directory markers and other content before treating them as CR-38 supporting artefacts.

## 3. Existing assessment evidence

The prior CR-IA-CAT-13 assessment and CR-IA-CAT-14 migration report remain useful historical evidence, but their baseline was 58 records and predates the current 4,198-record population. They must not be extrapolated as if they assessed the present population.

The prior assessment identified recurring information gaps in the earlier 58-record cohort: business relevance, scope, consumer guidance, decision relevance and quality/limitations. It also recorded that optional directories were absent in that cohort. These are pilot hypotheses, not current 4,198-record prevalence claims.

## 4. Representative pilot candidates

The following four candidates provide one initial package from each storage family. Selection is provisional pending the pilot's source and content verification. The pilot must not infer that a family is homogeneous from one example.

| Family | Candidate | Declared form | Initial pattern to test |
|---|---|---|---|
| `process` | `dea:information-asset-process-deliverable-ao-activate-bsjbfc` | report | Process-output evidence, declared `produces` relationship, and evidence navigation |
| `capability` | `dea:information-asset-ecf-cell-agency-organization-activate` | dashboard | Capability-catalogue source, classification assertion, no direct process/data relationship |
| `metric` | `dea:information-asset-metric-measure-3-d-secure-pass-rate` | report | Metric-source reference, specification/measure-definition potential, source resolvability |
| `ungrounded` | `dea:information-asset-acquisition-channel-design` | document | Process-derived evidence with explicit classification deferral and relationship interpretation requiring verification |

### Candidate-specific cautions

- **Process:** the source is a canonical process record in the Business Process catalogue. Inspect that source and the declared process-output context before proposing a specification or usage guide.
- **Capability:** the cited source is a capability-catalogue classification view. Determine whether it is authoritative for the dashboard's content, or merely its discovery/intake provenance.
- **Metric:** the evidence reference currently appears as `dea:metric-3-d-secure-pass-rate` without an owner/repository/path. Treat source resolution as an explicit pilot finding; do not silently rewrite it.
- **Ungrounded:** the current README's relationship summary appears to show `consumes` and `produces` entries whose target is the same Information Asset. Inspect canonical YAML and the source process before interpreting these assertions. Do not repair or infer relationship endpoints within this CR-38 pilot.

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
