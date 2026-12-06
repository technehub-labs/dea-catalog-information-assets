# CR-IA-CAT-38: Entity Documentation Package Enrichment and Artefact Conventions

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-38 |
| **Title** | Entity documentation package enrichment and artefact conventions |
| **Status** | In Progress (PR #52; PRs #50–#51 merged) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-05 |
| **Depends on** | CR-IA-CAT-03 record documentation standard; CR-IA-CAT-14 enriched README and folder-package baseline; CR-IA-CAT-36 repository documentation architecture; CR-IA-CAT-37 generated discovery projection |
| **Canonical data changes** | None proposed |

## 1. Summary

Enrich the documentation and supporting artefact conventions for canonical Information Asset packages. Establish a repeatable way for business users, architects, information stewards, technical consumers and AI agents to understand an asset's purpose, scope, use, evidence, dependencies, controls and limitations, while preserving the canonical entity YAML as the sole authority for entity attributes and asserted relationships.

This CR extends, rather than replaces, the package baseline established by CR-IA-CAT-14. The existing baseline is:

- `<canonical-id>.yaml` — canonical entity declaration;
- `README.md` — 12-section entity documentation entry point;
- `evidence/README.md` — evidence-source navigation and retained-material status;
- `references/README.md` — declared relationship and external-reference navigation.

CR-38 addresses the next layer: consistent conventions for useful supporting material, meaningful links between package components, and validation of package integrity. It does not require every entity to have every optional directory or artefact.

## 2. Problem and rationale

The CR-14 baseline provides consistent identity, definition, evidence and relationship documentation. However, the package structure does not yet provide sufficiently explicit conventions for supporting materials that may be necessary to use or govern an Information Asset, such as:

- a data/report specification, field or measure definitions, format or interface contract;
- consumer instructions, access/use constraints and operational context;
- grounded examples or sample outputs;
- diagrams showing scope, flow, lineage or relationships where supported by authoritative sources;
- ownership, stewardship, quality, retention or control material;
- evidence and external references whose source, version, rights and verification state need to remain clear.

Without conventions, packages risk becoming inconsistent collections of files, duplicating canonical YAML, embedding unsupported assumptions, or copying evidence that should remain in its authoritative source system.

## 3. Objectives

1. Define a package information architecture that extends the CR-14 baseline without changing canonical entity paths or identity.
2. Define the purpose, admissible content and entry-point navigation for optional package components.
3. Establish evidence and artefact citation conventions, including source identity, repository/path or URI, version/date where available, access constraints, rights/redistribution status and verification state.
4. Distinguish canonical facts, sourced supporting material, derived explanatory material, examples and unresolved documentation gaps.
5. Improve business and technical usability without duplicating canonical attributes or inventing business meaning.
6. Add automated checks for package structure, required navigation, local links and artefact metadata where applicable.
7. Roll out through a representative pilot and evidence-based migration tranches.

## 4. Proposed package architecture

The canonical YAML and CR-14 baseline files remain mandatory. Optional components are created only when relevant, supported by evidence and useful to a consumer.

| Component | Purpose | Admission rule |
|---|---|---|
| `specification/` | Definitions of structure, fields, measures, formats, interfaces or contracts | Only when a specification is available or formally authored and reviewed |
| `usage/` | Consumer guidance, access/use instructions, interpretation, operational context and known constraints | Only when supported by an owner or authoritative usage source |
| `examples/` | Illustrative examples, sample outputs, queries or mappings | Must be clearly labelled; synthetic examples must be explicitly identified as synthetic |
| `diagrams/` | Scope, information flow, relationship, lineage or architecture diagrams | Every asserted node/edge and boundary must be grounded and traceable |
| `governance/` | Ownership detail, quality assessments, controls, retention, review and stewardship material | Must distinguish approved policy/control from proposal or assessment |
| `evidence/` | Existing evidence navigation; optional `sources/` for retained source material | Retain only where permitted, useful and reproducible; otherwise cite the authoritative source |
| `references/` | Existing relationship navigation and external references | Canonical relationship instances remain in entity YAML |

Each **entity-package root** `README.md` remains the primary entry point for that entity and retains the CR-IA-CAT-14 12-section contract. This is distinct from the **repository-level** `README.md`, which CR-IA-CAT-36 established as a 13-section catalogue entry point. CR-38 changes neither contract. Entity-package navigation must be incorporated without changing the 12 prescribed section headings or their order unless a separate amendment is approved.

No `package.yaml` or second entity manifest is proposed at this stage. A manifest should be considered only if the pilot demonstrates a concrete machine-readable need that cannot be met by the canonical record, `CATALOG.yaml`, `DISCOVERY.yaml` and deterministic directory inspection.

## 5. Evidence and artefact conventions

Every supporting artefact must make its status and authority clear. The standard should define a lightweight header or companion metadata convention appropriate to the artefact type. Metadata obligations must be classified as **required**, **conditionally required**, **optional**, or **unknown/not documented**; a field is required only when its absence would prevent safe identification, interpretation or governance of that artefact. The convention should cover, where applicable:

- title and purpose;
- associated canonical Information Asset ID;
- artefact type and status (for example, authoritative source, approved specification, derived explanation, illustrative example or draft);
- source repository/system and stable path or URI;
- source version, release or observation date where available;
- author/owner or responsible steward where known;
- verification/review state and date where applicable;
- licence, confidentiality or redistribution constraint where known;
- related canonical IDs and exact relationship predicates only where asserted.

Do not force unknown metadata to be populated with guesses. Use explicit states such as `Not documented`, `Not assessed` or `Pending validation` where appropriate.

Evidence references do not by themselves prove evidence sufficiency, accuracy or current validity. The package must not copy restricted or transient source material merely to make the repository appear self-contained.

## 6. Package navigation and consumer experience

The entity-package root `README.md` should allow a reader to answer, or explicitly discover that the package does not yet answer:

- What is this asset and what business purpose does it serve?
- What information does it contain and what are its scope boundaries?
- Who produces, owns, stewards and consumes it?
- How is it accessed or used, and what constraints apply?
- What evidence grounds the declaration and where is the source of truth?
- What specifications, examples, diagrams or governance materials are available?
- Which relationships are asserted, and which are pending or unsupported?
- What quality, freshness, lifecycle and documentation limitations remain?

Business-facing explanations must remain distinct from technical contracts and governance assertions. Navigation should be useful to both human readers and agents, with stable relative links and canonical IDs.

## 7. Pilot and migration strategy

A staged migration is preferred over generating empty directories or rewriting all 4,198 packages in one operation.

1. **Inventory and gap assessment:** inspect the existing CR-14 packages and classify existing supporting material, missing navigation, duplicated content, unsupported claims and broken references.
2. **Representative pilot:** select a stratified sample across the four current storage families (`process`, `capability`, `metric`, `ungrounded`), varied consumption forms and evidence/relationship patterns. Include packages with richer source material and packages where the honest outcome is that no optional artefact is currently justified.
3. **Standard and templates:** publish the package standard, directory guidance, artefact conventions and worked examples based on the pilot.
4. **Validation:** extend the existing documentation gate with deterministic package checks while retaining CR-14 checks.
5. **Migration tranches:** migrate only packages where the audit identifies a concrete improvement. Track coverage, exceptions and findings; do not create placeholder directories for completeness metrics.
6. **Review:** report pilot and tranche results, then decide whether broader migration is warranted.

## 8. Validation requirements

The implementation should extend, not weaken, the existing documentation validator. Validation must distinguish deterministic **structural checks** from **semantic assurance** that requires steward or domain review. A passing structural gate confirms package integrity and convention compliance; it does not certify that source evidence is sufficient, that an artefact is accurate/current, or that a diagram's domain interpretation is correct. Proposed checks include:

- mandatory CR-14 baseline files exist for every canonical package;
- canonical YAML identity, README identity and package folder identity remain consistent;
- all local package navigation links resolve;
- optional component directories follow the approved names and documented purpose;
- each retained supporting artefact is discoverable from the package README or the relevant evidence/references index;
- required artefact metadata is present for the relevant artefact type, without requiring unknown values;
- diagrams and examples carry source/status caveats and do not create unsupported semantic assertions;
- evidence and references point to stable, traceable sources where available;
- no package document contradicts canonical entity attributes or invents relationship predicates, endpoints, inverse edges, classification or lineage;
- generated `CATALOG.yaml` and `DISCOVERY.yaml` remain derived inventory/navigation outputs and are not edited as canonical entity sources.

## 9. Scope boundaries and non-goals

- No change to the Information Asset metamodel or canonical entity schema.
- No change to canonical IDs, folder paths, lifecycle, evidence, provenance, governance or relationship instances unless separately authorised through a specific CR.
- No inferred relationships, reverse edges, ECF coordinates, classifications, data lineage or ownership.
- No replacement of the CR-14 12-section README contract.
- No blanket creation of optional directories or empty placeholder files.
- No repository-wide copying of external evidence, restricted files or source-system content.
- No new package manifest unless the pilot establishes a clear requirement.
- No hosted documentation portal or search service; downstream consumers may use the canonical and generated discovery artefacts.

## 10. Deliverables

1. Package inventory and gap-assessment report.
2. `docs/ENTITY-PACKAGE-STANDARD.md` defining baseline, optional components, metadata and evidence conventions.
3. `docs/ENTITY-PACKAGE-TEMPLATE.md` and representative worked package examples.
4. Updated package root navigation guidance and any necessary evidence/reference templates.
5. Validator enhancements and fixtures for valid, invalid, incomplete and exception cases.
6. Pilot migration and conformance report with findings and explicit exclusions.
7. A measured tranche plan for any subsequent migration.

## 11. Acceptance criteria

1. The standard explicitly builds on CR-IA-CAT-14 and preserves its mandatory package baseline and 12-section README contract.
2. Each optional directory has a documented purpose, content boundary and admission rule.
3. Evidence and artefact conventions distinguish canonical sources, approved artefacts, derived explanations, examples and drafts.
4. No mandatory empty directories or unsupported placeholder content are introduced.
5. A representative pilot covers all four current storage families and multiple consumption/evidence patterns.
6. Pilot packages have working navigation and traceable supporting artefacts where such artefacts are available.
7. Validator checks package identity, required baseline, local links and applicable artefact conventions without weakening existing gates; semantic assurance obligations remain explicit for steward/domain review.
8. Examples and diagrams preserve semantic authority and do not infer relationships or classifications.
9. A report records coverage, exceptions, findings and recommended migration tranches.
10. No canonical entity or metamodel changes are made by this CR.

## 12. Governance and implementation notes

CR-IA-CAT-38 is now In Progress. PR #47 established the package inventory and representative four-family source assessment. PR #49 integrates the metric specification-reference pilot with the package standard, template and convention decision report. This does not constitute semantic certification of the 4,198 packages or approval of a blanket migration.

PR #50 is merged. Its catalogue workflow completed successfully: the entity-package validator examined 4,198 packages with zero findings, all five regression tests passed, and the existing catalogue, crosswalk and discovery checks remained green. PR #51 is also merged and reconciles the current-main inventory baseline. The census records one optional `specification/` component (the metric source pointer from PR #49) and no other optional components. These results establish structural conformance only; they do not certify semantic correctness, evidence sufficiency, source currentness, rights or domain interpretation.

PR #52 records a targeted expansion of the pilot by seven additional packages, bringing the purposive sample to 11 across the four storage families. The expanded review confirms one additional bounded `specification/` pointer candidate (30-Day Readmission Rate (Deep Dive)); it does not justify usage, examples, diagrams, governance or retained evidence components in the other reviewed cases. It also records unresolved source/relationship assurance questions: candidate Task sources for active process-deliverable assets, an unresolved ABE mapping locator for AI Model, and textual but not identifier-level corroboration for the acquisition requirements input. These questions are not resolved by package structure and must not be silently converted into canonical changes.

The next implementation step is a single reviewed metric specification-pointer pilot, followed by a decision on the comparison metric. Canonical evidence-reference corrections, lifecycle reconciliation and relationship changes remain separately scoped. The expanded sample is not a prevalence study and does not authorise blanket migration.

The existing package structure and canonical YAML remain authoritative under the current repository governance. CR-38 enriches how supporting information is organised and consumed; it does not create a second entity model.
