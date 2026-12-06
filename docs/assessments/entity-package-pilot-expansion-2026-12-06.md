# CR-IA-CAT-38: Targeted Entity Package Pilot Expansion

**Assessment date:** 2026-12-06  
**Repository baseline:** `main` at `863e4f2a6737297c7acd90db77e17d3863ae92cc` (PR #51 merge)  
**Scope:** seven additional canonical Information Asset packages across the four storage families  
**Method:** inspect canonical Information Asset YAML and package README/evidence navigation, then resolve cited upstream source records or documents where available. This is a bounded source and consumer-value review, not population-wide semantic certification.

## 1. Purpose and relationship to the initial pilot

The initial four-family pilot (one package per storage family) established the first component admission convention and a no-component disposition for three samples. This expansion adds seven records to test whether those findings hold across different consumption forms, source patterns and relationship declarations.

The expanded sample now comprises **11 packages in total**: the original four plus the seven reviewed here. It remains a purposive sample, not a statistically representative or prevalence study. It cannot justify blanket migration across the 4,198-package catalogue.

No canonical Information Asset YAML, relationships, schemas, generated projections or package contents were changed by this assessment.

## 2. Additional sample

| Family | Additional candidate | Consumption form | Review focus |
|---|---|---|---|
| `process` | `dea:information-asset-process-deliverable-ao-activate-confirm-e55pff` | report | Source Task lifecycle, output evidence and whether a report specification exists |
| `process` | `dea:information-asset-process-deliverable-ao-activate-intake-b6qpzx` | report | Intake output, source traceability and whether consumer guidance is evidenced |
| `metric` | `dea:information-asset-metric-measure-a-b-test-cycle-time` | report | Single-input formula, unit and canonical metric source |
| `metric` | `dea:information-asset-metric-measure-30-day-readmission-rate-deep-dive` | report | Multi-input formula, unit and canonical metric source |
| `capability` | `dea:information-asset-capability-artifact-business-capability-discovery-views` | document | Normative source document versus generated discovery outputs |
| `ungrounded` | `dea:information-asset-ai-model` | report | Published-document evidence resolvability |
| `ungrounded` | `dea:information-asset-acquisition-requirements-baseline` | document | Process-input corroboration and relationship identity |

## 3. Source verification and disposition

### 3.1 Process deliverables

**Confirmation deliverable.** The cited upstream Task file resolves at the declared repository path. It defines a confirmation trigger and outcome, identifies the task responsibility and boundaries, and includes a plain-language description and worked example. The Task's own `lifecycle_status` and `status` are both `candidate`; the Information Asset package is `active`. The source describes the Task's phase result, but does not establish a separately governed report schema, report format, access method or consumer operating instruction.

**Intake deliverable.** The cited upstream Task file also resolves. It defines intake trigger/outcome, responsibility, boundaries and a worked example. Its lifecycle/status are likewise `candidate`, while the Information Asset is `active`. The source does not establish a separate report specification or an operational access procedure.

**Disposition:** no `specification/` or `usage/` component is justified for either package on the inspected evidence. Do not turn the Task's phase-result prose into a report contract. Record the active-asset/candidate-source lifecycle difference as a domain-review question; do not silently change either canonical lifecycle in CR-38.

### 3.2 Metric measures

Both cited canonical Metric YAML files resolve in `technehub-labs/dea-catalog-metrics` and are version `1.1.0`, lifecycle `admitted`.

- **A-B Test Cycle Time:** formula `Days from Hypothesis to Decision`, unit `day`, directionality `lower_is_better`, with a single named formula input.
- **30-Day Readmission Rate (Deep Dive):** formula `Readmissions within 30 Days / Discharges`, unit `percent`, directionality `lower_is_better`, with two named formula inputs.

The upstream Metric YAML owns the measure semantics. The Information Asset YAML and README currently cite only the bare metric identifier, not a stable `owner/repository:path` reference. The README therefore does not give a reader a direct, resolvable navigation path to the formula, unit and directionality contract.

**Disposition:** both are credible candidates for a `specification/` source-pointer component, with no copied formula or duplicated metric semantics. The 30-day readmission measure is the preferred next bounded pointer pilot because its two-input formula provides a stronger test of navigation to a substantive metric contract. The A-B Test Cycle Time record remains a comparison case; do not create both components until the first pointer has been reviewed and its maintenance value confirmed.

This component decision does not amend the canonical Information Asset evidence reference. Any correction to the bare canonical evidence reference remains a separate, explicitly scoped canonical-data change.

### 3.3 Capability discovery views

The cited `docs/BUSINESS-CAPABILITY-DISCOVERY-VIEWS.md` source resolves in `technehub-labs/dea-catalog-business-capabilities`. It defines normative derivation contracts, deterministic generated outputs, freshness validation and limitations. The Information Asset is the source document itself, rather than a derivative copy of the generated views.

**Disposition:** no local `specification/`, `usage/` or `diagrams/` component is justified. A second package document would duplicate the authoritative source. If a consumer needs the generated views, the source document's own output links and repository navigation are the appropriate route.

### 3.4 Ungrounded assets

**AI Model.** The package cites `ABE_to_Entity_Mapping.md (abe_id 115)`, but the citation does not identify an owning repository, exact path or stable URI. The source cannot be resolved from the package's current evidence reference alone. The package README repeats the same incomplete reference.

**Disposition:** no component can be admitted until the source is located and verified. Do not infer a repository or copy a presumed mapping document. The unresolved evidence locator should be routed to the relevant catalogue steward for source identification.

**Acquisition Requirements and Channel Performance Baselines.** The cited Business Process source resolves. Its `inputs[0]` entry is named “Acquisition requirements and channel performance baselines” and describes the corresponding input. The Information Asset declares a `consumes` relationship from that process to this asset. However, the process input does not carry the Information Asset's canonical ID; the match is textual, not identifier-level. The source Process also has `lifecycle_status: candidate`.

**Disposition:** the source supports contextual alignment, but does not independently establish an identifier-level link between the process input and the Information Asset. Keep this as a source/relationship assurance question for separate domain review. Do not create a usage guide or relationship diagram that presents the consumer binding as independently corroborated.

## 4. Cross-sample findings

| Finding | Evidence from expanded sample | CR-38 treatment |
|---|---|---|
| A canonical upstream specification can provide real consumer value when the package has only a bare identifier | Both metric sources are admitted canonical Metric records with explicit formulas and units | Admit one additional `specification/` pointer as a bounded follow-on pilot; reference, do not replicate |
| A source record may be structurally resolvable but not lifecycle-equivalent to the Information Asset | Both process deliverable sources are candidate Tasks; their Information Assets are active | Preserve both states; require domain review before any semantic/lifecycle conclusion |
| An asset may itself be the authoritative supporting document | Capability discovery-views asset is the normative source document | Link to the source; do not create a duplicate package component |
| Textual source alignment is weaker than canonical identifier-level linkage | Acquisition requirements label matches a Process input, but the input has no Information Asset ID | Record as partially corroborated; no diagram or usage assertion |
| An evidence label without repository/path/URI is not a resolvable source | AI Model package cites only a document filename and ABE number | Defer enrichment until the authority and exact location are verified |
| Optional components do not remedy gaps in mandatory README content | Metric, process and ungrounded READMEs still state that business relevance, scope, consumer access or quality are not documented | Track as CR-14 documentation-content gaps; do not create empty optional components as a substitute |

## 5. Revised component disposition

| Component | Expanded-pilot disposition |
|---|---|
| `specification/` | One additional candidate approved for a bounded pointer pilot: 30-Day Readmission Rate (Deep Dive). A-B Test Cycle Time is retained as a comparison candidate pending review of the first pointer. |
| `usage/` | No new component justified. Access routes, permissions and consumer procedures were not evidenced. |
| `examples/` | No new component justified. Existing upstream worked examples describe process activity, not actual Information Asset report outputs. |
| `diagrams/` | No new component justified. The inspected process/asset bindings contain unresolved identity or lifecycle assurance questions. |
| `governance/` | No new component justified. No additional approved governance artefact was identified in this sample. |
| `evidence/sources/` | No retained source copy justified. Stable upstream references are preferable; one source locator remains unresolved. |

This is an admission decision for one bounded pointer pilot, not an instruction to create all listed directories or to migrate other packages.

## 6. Next work package

1. Prepare one `specification/README.md` pointer for the 30-Day Readmission Rate (Deep Dive) package, using the upstream admitted Metric YAML as the sole specification authority.
2. Confirm the exact upstream path, source lifecycle/version, verification date and link behaviour in the component metadata.
3. Ensure the package root README and evidence/references navigation point to the component without changing the CR-IA-CAT-14 section order.
4. Have the Information Asset and Metric domain stewards review the pointer's authority boundary and maintenance trigger.
5. Keep canonical evidence-reference correction, process/asset lifecycle reconciliation, the acquisition-input identity question and AI Model source recovery outside that pointer change; raise separately scoped changes if required.
6. Reassess the A-B Test Cycle Time comparison case after the first pointer is reviewed.

## 7. Assurance boundary

This assessment verifies the existence and inspected content of selected source files. It does not certify the correctness or currentness of all source content, the sufficiency of evidence for all 4,198 records, or the semantic validity of every declared relationship. Structural validation remains a separate deterministic control. Domain review is required for lifecycle interpretation, source identity and relationship assertions.

No canonical Information Asset data was changed. No optional directories were created by this assessment.
