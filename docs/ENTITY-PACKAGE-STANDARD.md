# Entity Package Standard (CR-IA-CAT-38)

**Status:** Implementation standard, subject to CR-IA-CAT-38 review  
**Applies to:** Canonical Information Asset packages under `entities/v1-alpha/`  
**Authority:** Canonical Information Asset YAML remains authoritative for entity attributes and asserted relationships.

## 1. Purpose and governing principles

This standard extends the package baseline established by CR-IA-CAT-14. It governs how supporting documentation is admitted, classified, referenced, navigated and maintained. It does not create a second entity model.

Apply these principles:

1. **Canonical-first:** entity identity, attributes, lifecycle and relationship instances come from the canonical YAML. Supporting documents explain or point to those facts; they do not redefine them.
2. **Evidence before enrichment:** add a component only when an identifiable source or reviewed authoring basis exists and the component improves interpretation, use or governance.
3. **Reference before replication:** link to an authoritative source when it is accessible and stable. Retain a copy only when permitted, useful and maintainable.
4. **Explicit uncertainty:** unknown, unverified, inaccessible and not-assessed states are recorded as such. They are not completed by inference.
5. **Consumer value:** package enrichment must improve a real business, architectural, stewardship or technical task.
6. **Separation of assurance:** automated checks establish deterministic package integrity. They do not certify semantic correctness, evidence sufficiency or currentness.
7. **Incremental adoption:** no blanket directory creation, placeholder artefacts or repository-wide migration for appearance or coverage metrics.

## 2. Mandatory package baseline

Every canonical package retains the CR-IA-CAT-14 baseline:

| Path | Requirement | Authority / purpose |
|---|---|---|
| `<canonical-id>.yaml` | Mandatory | Canonical entity declaration and asserted relationship instances |
| `README.md` | Mandatory | Primary package entry point; exact CR-IA-CAT-14 12-section contract |
| `evidence/README.md` | Mandatory | Evidence source navigation and retained-material status |
| `references/README.md` | Mandatory | Declared relationship and external-reference navigation |

The repository-level catalogue README is a separate artefact governed by CR-IA-CAT-36 and retains its 13-section structure. This standard changes neither README contract.

The entity README headings must remain exactly as defined by CR-IA-CAT-14 and in their prescribed order. Package navigation is added within the existing sections, especially **Evidence and Provenance**, **Relationships and Dependencies**, **Consumption and Usage**, and **Quality and Limitations**. Do not introduce a thirteenth entity README section.

## 3. Optional component architecture

Optional directories are created only when at least one admitted artefact belongs there. Do not create empty directories.

| Component | Intended content | Admission test | Boundary |
|---|---|---|---|
| `specification/` | Data/report structure, field or measure definitions, formats, interfaces, schemas or technical contracts | A material specification exists, is authoritatively sourced, or is formally authored and reviewed | Link to the authority; do not duplicate a live canonical specification |
| `usage/` | Consumer instructions, access procedures, interpretation guidance, operating context and known use constraints | Instructions are supported by an accountable owner or authoritative operational source | Do not invent consumers, access routes, permissions or operational practices |
| `examples/` | Worked examples, sample outputs, queries, mappings or illustrative scenarios | Example materially clarifies use and has a traceable basis | Label illustrative versus actual; synthetic content must say **Synthetic example** |
| `diagrams/` | Scope, information flow, architecture, lineage or relationship diagrams | Every material node, edge and boundary can be traced to an authoritative source or explicitly marked as a proposal | No inferred relationship, inverse edge, lineage, ownership or classification |
| `governance/` | Ownership detail, stewardship, quality assessment, controls, retention, review and approval artefacts | A governed source or accountable review supports the content | Distinguish approved policy/control from assessment, proposal or unresolved issue |
| `evidence/sources/` | Retained source material and supporting evidence files | Retention is permitted, necessary, useful and reproducible | Prefer a stable source reference where copying creates rights, privacy, freshness or duplication risk |
| `references/` | Existing relationship navigation and external references | Update the existing index when an additional reference or artefact is admitted | Canonical relationship instances remain exclusively in entity YAML |

The directories above are controlled names, not a requirement to instantiate all of them. A package may legitimately contain only the mandatory baseline.

### 3.1 Component admission record

For each new optional component, the authoring change must make clear:

- the canonical Information Asset ID it belongs to;
- the consumer problem the component addresses;
- the artefact type and authority/status;
- the source or review basis;
- why a link, existing package document or canonical source is insufficient;
- the package entry point(s) that navigate to it;
- any unresolved source, rights, access or assurance limitations.

This information may be expressed in the component README and pull request evidence. A separate manifest is not required.

## 4. Artefact authority and status

Every supporting artefact must be distinguishable from the canonical entity declaration. Use one primary authority class:

| Class | Meaning | Permitted treatment |
|---|---|---|
| **Canonical source** | The governed record or source system that owns the relevant facts or contract | Link to it; do not silently restate it as package-owned |
| **Approved supporting artefact** | A reviewed specification, instruction, control or other artefact approved by its accountable authority | Retain or reference with approval and source context |
| **Derived explanation** | A package-authored explanation derived from identified sources | Cite its basis, label it non-canonical and maintain it against those sources |
| **Illustrative example** | An example intended to clarify, not assert actual production state | Label actual versus synthetic; state relevant limitations |
| **Draft or assessment** | Work in progress, analysis, gap report or proposed content | Label its draft/assessment state and do not present it as approved policy or fact |

A component's verification state is separate from its authority class. Use a precise state such as **Verified source pointer**, **Reviewed**, **Pending validation**, **Not assessed**, or **Not documented**. Do not use “verified” to imply semantic approval.

## 5. Metadata applicability

Metadata obligations are artefact-type-specific. Classify each field as **Required**, **Conditional**, **Optional**, or **Unknown / not documented**. Conditional means required only when the relevant source or context makes the value applicable and available. Unknown is a valid recorded state, not a value to be guessed.

| Metadata field | Source pointer | Locally authored specification / guide | Example | Diagram | Governance artefact |
|---|---|---|---|---|---|
| Associated canonical Information Asset ID | Required | Required | Required | Required | Required |
| Component type and purpose | Required | Required | Required | Required | Required |
| Authority class and artefact status | Required | Required | Required | Required | Required |
| Source repository/system and exact path/URI | Required | Conditional | Conditional | Required for sourced claims | Required for sourced claims |
| Source canonical ID | Required when source has one | Conditional | Conditional | Conditional | Conditional |
| Source version/release/date | Conditional when published | Conditional | Conditional | Conditional | Conditional |
| Verification/review state and date | Required for a verified pointer | Required | Required | Required | Required |
| Author/owner/steward | Conditional; otherwise state unknown | Required when known; otherwise state unknown | Conditional | Conditional | Required when known; otherwise state unknown |
| Licence/rights/redistribution | Conditional; otherwise state not assessed | Conditional | Required before redistribution of sourced material | Conditional | Conditional |
| Related canonical IDs and predicates | Conditional; only if asserted | Conditional | Conditional | Conditional; every asserted edge must be grounded | Conditional |
| Limitations and unresolved issues | Required when material | Required when material | Required when material | Required when material | Required when material |

The metric specification-reference pilot in `docs/assessments/metric-specification-pilot-2026-12-06.md` is the worked example for a source pointer. It records source identity, exact path, version/lifecycle, verification date, authority boundary and unknown rights/maintainer states without copying the metric formula.

### 5.1 Explicit unknown-state vocabulary

Use the smallest accurate statement:

- **Not documented:** the source does not state the information.
- **Not assessed:** no assessment has been performed.
- **Pending validation:** a claim or source requires verification.
- **Not applicable:** the field does not apply; provide a short reason.
- **Access restricted:** the source exists but the reader cannot access it under current permissions.
- **Not verified:** a reference has been recorded but not resolved and checked.

Do not treat these states as interchangeable.

## 6. Source and evidence reference conventions

A source reference should be resolvable by another reviewer. Record, where applicable:

- source organisation/repository or system;
- exact repository path or stable URI;
- source canonical ID or document identifier;
- version, release, lifecycle or observed date when exposed by the source;
- verification date and what was actually checked;
- source owner/maintainer only when identified by the source;
- access, confidentiality, licence and redistribution status when known;
- discrepancy between source documentation and its canonical record.

A repository URL alone is insufficient when an exact file path is available. A source-credit string is not a licence. A successful URL resolution is not proof of content correctness, rights to reproduce, or continuing availability.

When a source has a discrepancy, point to the authority that owns the relevant fact, record the discrepancy and route correction to that source's owner. Do not repair another catalogue's content within this repository's package.

## 7. Package navigation contract

The entity root README remains the primary entry point. Use existing CR-14 sections rather than adding headings:

- **Consumption and Usage:** link to admitted usage guidance and examples.
- **Relationships and Dependencies:** explain the canonical YAML relationship boundary and link to references.
- **Evidence and Provenance:** link to evidence index and source-backed supporting artefacts.
- **Quality and Limitations:** expose known gaps, source caveats, review state and limitations.
- **Definition:** distinguish the verbatim canonical description from explanatory text.

The `evidence/README.md` remains the evidence navigation index. The `references/README.md` remains the relationship and external-reference index. Both should link to relevant optional components when present. Do not create duplicate lists that can drift.

All internal package links must be relative and resolve within the repository. External links should target the exact source resource where possible. Use canonical IDs as stable identifiers in prose and tables.

## 8. Semantic and governance boundaries

Supporting documents must not:

- contradict canonical YAML attributes or lifecycle;
- create or imply relationship predicates, endpoints, inverse edges or direction not asserted in canonical YAML;
- infer ECF coordinates, classifications, data lineage, ownership, consumer identity or permissions;
- present a candidate source as admitted or approved;
- turn an example into a claim about production data;
- describe a control or policy as approved when it is only proposed or assessed;
- claim that evidence is sufficient merely because a source is linked;
- copy restricted or transient source content without permission and a retention rationale.

A diagram, example or derived explanation that makes domain claims requires steward/domain review. A validator can check that the artefact is labelled and has source references; it cannot certify the truth of its interpretation.

## 9. Validation model

Extend the existing documentation gate without weakening CR-IA-CAT-14 checks. Implement checks in layers.

### 9.1 Deterministic structural checks

The deterministic implementation is maintained in [scripts/check_entity_packages.py](../scripts/check_entity_packages.py), invoked after Gate 6 by the catalogue workflow. Its scope and regression coverage are recorded in [the validator implementation assessment](./assessments/entity-package-validator-2026-12-06.md). It enforces:

1. Every canonical package retains the four mandatory baseline files.
2. Package directory ID, YAML ID and README identity remain consistent.
3. The exact CR-IA-CAT-14 12 headings remain present and ordered.
4. The canonical description blockquote remains an exact match.
5. All local Markdown links resolve.
6. Optional directory names belong to the approved vocabulary.
7. Every optional component is discoverable from the root README or the relevant evidence/references index.
8. A component README identifies its associated canonical Information Asset, component type/purpose, authority class and status.
9. Source pointers include a source repository/system and exact path/URI, plus the source ID where one exists.
10. Metadata values use explicit unknown-state language where applicable; required fields are not silently omitted.
11. No package manifest is required or generated.
12. `CATALOG.yaml` and `DISCOVERY.yaml` remain generated projections and are not treated as canonical package sources.

### 9.2 Human semantic assurance

Steward/domain review remains responsible for:

- source authority and relevance;
- evidence sufficiency and source currentness;
- correctness of interpretations, examples and diagrams;
- business meaning and consumer suitability;
- policy/control approval;
- rights, confidentiality and redistribution decisions where specialist judgement is needed.

A passing structural gate must be reported as **structural conformance**, not semantic certification.

### 9.3 Exception handling

An exception must identify the package, rule, reason, evidence, owner/reviewer and review date or expiry condition. Exceptions do not rewrite canonical facts and must not silently disable unrelated checks. Do not encode exception handling as a blanket bypass.

## 10. Adoption and change control

Adopt this standard incrementally:

1. Preserve the existing package baseline.
2. Admit optional components only where the source and consumer-value tests pass.
3. Pilot validator rules against valid, invalid, incomplete and exception fixtures before applying them to the full catalogue.
4. Report structural coverage, exceptions and semantic-review findings separately.
5. Migrate only packages with evidenced improvements; do not create placeholders.
6. Raise canonical data, evidence, relationship or metamodel corrections through their own governed changes.

No `package.yaml` or parallel manifest is introduced by this standard. Reconsider that decision only if a concrete machine-readable requirement cannot be met by canonical YAML, `CATALOG.yaml`, `DISCOVERY.yaml` and deterministic directory inspection.
