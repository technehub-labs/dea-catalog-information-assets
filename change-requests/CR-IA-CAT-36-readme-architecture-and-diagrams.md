# CR-IA-CAT-36: README Architecture, Catalogue Discovery and Relational Diagrams

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-36 |
| **Title** | Reframe the repository README as the Information Asset domain catalogue entry point, with architecture and relationship diagrams |
| **Status** | Proposed |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalogue enrichment and assurance |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | Existing catalogue contracts and CR-IA-CAT-14 record package standard |
| **Canonical data changes** | None |

## 1. Summary

Reframe the repository root README as the authoritative human-facing entry point to the Information Asset domain catalogue. The README will explain the domain, its position in OpenDEAM, its boundaries with adjacent entity types, how to discover and interpret records, and how the catalogue is used by architecture, information governance, data, analytics and AI-enabled operating practices.

Add a governed set of illustrative Mermaid diagrams, including repository-level relational diagrams that explain the Information Asset catalogue's place in the TechNeHub Labs DEA architecture. Diagrams are informative views only: they must not introduce, imply or override semantic relationships, repository ownership, dependency pins or authority boundaries not supported by canonical repository artefacts.

This CR establishes the README architecture and diagram contract. It does not change canonical Information Asset records, relationship instances, metamodel semantics, root-model allocations, dependency pins or catalogue admission policy.

## 2. Repository reconnaissance and verified authority boundaries

The README and diagrams must reflect these verified contracts:

1. `dea-architecture-framework` is the root OpenDEAM authority for architecture layers, building blocks, entity allocation and root-model relationships. This catalogue pins root model v0.8.0.
2. `dea-metamodel` is the canonical semantic authority for entity definitions, relationship semantics and schemas. This catalogue pins metamodel 1.0.0.
3. `dea-metaframework` owns the Enterprise Concept Framework (ECF) and shared catalogue conventions/tooling. This catalogue pins metaframework v2.6.0.
4. `dea-catalog-information-assets` owns canonical Information Asset instances and their catalogue documentation.
5. `dea-catalog-information-classes` owns Information Class instances. Information Asset records carry the mapped-side `dea:maps-to` classification relationship; the class catalogue validates its counterpart.
6. `dea-catalog-data-entities` owns Data Entity instances. `derived-from` lineage is represented only where a canonical target exists and the relationship is asserted in the record.
7. `dea-catalog-knowledge-assets` owns Knowledge Asset instances. Knowledge Assets are applied know-how; they are not interchangeable with Information Assets.
8. `dea-catalog-information-models` owns Information Model instances. Information Models specify information structure and semantics; they are not Information Assets.
9. `dea-catalog-business-capabilities` is a downstream consumer of Information Asset identifiers through its `realization.information` references (as declared by this catalogue's dependency manifest).

The diagrams must distinguish upstream normative authorities, peer catalogues, relationship counterparts and downstream consumers. A dependency pin is not automatically a semantic relationship between entity instances.

## 3. README information architecture

Reorganise the README into the following reader journey:

1. **Introduction** — what the catalogue is, why it exists and the problem it solves.
2. **Information Asset in OpenDEAM** — canonical definition, identity, allocation and metamodel links.
3. **Conceptual Model** — the Information Asset's position relative to Data Entity, Information Model, Information Class, Knowledge Asset and Business Object.
4. **Catalogue Scope and Boundaries** — what belongs here and what belongs in sibling catalogues.
5. **Catalogue Inventory and Discovery** — current canonical count and inventory navigation generated from or checked against `CATALOG.yaml`; discovery by consumption form, classification, grounding family and record.
6. **Information Asset Record** — canonical YAML, 12-section README, evidence and references package.
7. **Relationships, Classification and Traceability** — relationship direction, mapped-side classification, provenance and conditional lineage.
8. **How the Catalogue Is Used** — architecture, process and capability analysis, information governance, reporting/analytics, AI and agentic workflows; distinguish evidenced current use from illustrative use cases.
9. **Repository Architecture** — upstream authorities, peer catalogues, consumers and tooling.
10. **Repository Structure** — concise navigation to schemas, scripts, documentation, entities and change requests.
11. **Validation and Quality Assurance** — complete local gate sequence and CI parity.
12. **Governance and Contributions** — ownership, stewardship, CR discipline and contribution entry points.
13. **Related Repositories and Resources** — curated links to the relevant architecture repositories and viewers.

Move implementation chronology and detailed decision history out of the main narrative where appropriate; retain links to the CR register, Foundations, record standard and any project-status report. Do not delete useful governance material.

## 4. Diagram contract

Use GitHub-renderable Mermaid diagrams. Keep diagrams readable, domain-specific and visually restrained. Each diagram must have a title, a short explanatory caption and a clear indication when it is conceptual/informative rather than a normative relationship model.

### 4.1 Diagram A — OpenDEAM repository authority and dependency architecture

Show the layered repository architecture:

- T0: `dea-architecture-framework` — root model authority.
- T1: `dea-metamodel` — semantic definitions, relationship contracts and derived schemas.
- T2: `dea-catalog-information-assets` — this catalogue, alongside the relevant peer catalogues.
- Orthogonal: `dea-metaframework` — ECF and shared catalogue conventions/tooling.
- T3/consumer tooling: relevant viewers and tooling only where repository evidence confirms the relationship.

Use labelled arrows such as **allocates**, **defines semantics**, **pins**, **organises**, **instantiates**, **validates**, and **consumes**. Do not suggest that ECF is a layer or that the metaframework owns the root model.

### 4.2 Diagram B — Information Asset conceptual boundary and lifecycle

Distinguish the following concepts:

- Information Model: formal structure/semantics for a domain.
- Data Entity: persistent data structure.
- Information Asset: contextualised, consumption-oriented information form.
- Information Class: sensitivity/regulatory classification target.
- Knowledge Asset: explicit and durable applied know-how.
- Business Object: real-world entity of business interest.

Show only relationships whose predicates and direction are confirmed by the metamodel or canonical record contracts. In particular:
- show `maps-to` from an Information Asset record to its Information Class target;
- show `derived-from` only as a conditional lineage relationship when a canonical Data Entity target exists;
- show process `produces` / `consumes` relationships where declared by canonical process-IO records;
- show any `represents` or other relationship only if verified against the normative metamodel and current canonical records.

Do not depict Information Model → Information Asset or Knowledge Asset → Information Asset as formal typed relationships unless the metamodel defines those predicates and the relevant records assert them. Conceptual influence may be shown as a dotted, explicitly non-semantic annotation.

### 4.3 Diagram C — Cross-catalogue repository relationship map

Show this repository and the key related repositories:
- `dea-architecture-framework`
- `dea-metamodel`
- `dea-metaframework`
- `dea-catalog-information-classes`
- `dea-catalog-data-entities`
- `dea-catalog-information-models`
- `dea-catalog-knowledge-assets`
- `dea-catalog-business-capabilities`
- `dea-catalog-business-processes`, if confirmed by the process-IO record references.

Distinguish repository-level dependency/authority edges from entity-level typed relationship edges. Label the Information Class crosswalk and capability realization consumer specifically. Include only repositories verified through dependency manifests, canonical references or root-model allocations; any unverified relationship must be marked as a candidate for reconciliation, not presented as established.

### 4.4 Diagram D — Information Asset record package

Show the per-entity package:
- canonical YAML record (authoritative entity data);
- `README.md` (12-section explanatory documentation);
- `evidence/README.md` (evidence navigation);
- `references/README.md` (declared relationships and reference status);
- optional supporting evidence/reference artefacts only where they exist and are governed.

Make the authority distinction explicit: supporting files explain or substantiate the canonical record; they do not create alternate canonical values.

### 4.5 Diagram E — Evidence and admission lifecycle

Illustrate candidate → corroborated → reviewed → canonical, with evidence verification, steward review and CR-controlled admission. Do not conflate evidence maturity with entity lifecycle status.

## 5. Inventory and status reconciliation

The current README still describes a 58-record population, while the committed `CATALOG.yaml` reports 4,198 canonical records and 24 open change requests. The CR register also contains proposed admission tranches. These are materially different states and must not be conflated.

1. Treat the committed generated `CATALOG.yaml` as the authoritative source for the current canonical count, subject to regeneration and freshness validation.
2. Treat the CR register and actual merge status as the authority for whether a proposed admission is landed; a proposal must not be represented as admitted solely because its changes are present in a working branch or a stale narrative.
3. Reconcile the README status table and inventory presentation against the current main-branch state.
4. Generate or validate inventory summaries from canonical index/record data; do not hand-maintain duplicate counts.
5. Where the current repository state cannot establish a metric, label it unavailable or pending rather than infer it.

## 6. Local validation correction

The README's current local validation section omits schema, record-documentation and crosswalk gates despite listing them in the repository structure. Update it to run the complete required sequence, including:

- parsing and pointer checks;
- record posture;
- schema validation;
- record documentation;
- crosswalk validation;
- catalogue regeneration and strict index freshness;
- authorship validation.

Confirm exact script names and required arguments against the workflows and scripts on the target branch. The published local sequence must match CI's required gates; do not assume that the listed scripts alone constitute all workflow checks.

## 7. Scope and non-goals

In scope:
- root README restructuring and content improvement;
- Mermaid architecture, domain relationship, repository, package and lifecycle diagrams;
- accurate repository links and navigation;
- inventory/status reconciliation driven by canonical artefacts;
- correction of local validation instructions;
- documentation quality checks where proportionate.

Out of scope:
- changes to the OpenDEAM metamodel or root model;
- changes to entity allocation or dependency pins;
- canonical Information Asset YAML or relationship-instance changes;
- admission of discovery candidates or changes to classification decisions;
- changing sibling repository contracts;
- introducing new relationship predicates;
- asserting runtime integration or production use without evidence.

## 8. Acceptance criteria

1. README follows the approved 13-section reader journey and remains concise enough to function as the repository landing page.
2. Diagrams A–E are present, render on GitHub and have explanatory captions.
3. Repository architecture diagrams correctly distinguish T0/T1/T2/T3 and the orthogonal ECF/shared-tooling role.
4. Every asserted repository relationship is traceable to a dependency manifest, root-model allocation, workflow contract or canonical record reference.
5. Every typed entity relationship shown in the diagrams is supported by the normative metamodel and/or canonical records; conditional or conceptual relationships are visibly distinguished.
6. The Information Class `maps-to` contract, process `produces`/`consumes` edges and capability `realization.information` consumer reference are represented accurately.
7. README canonical counts and status are reconciled with current `CATALOG.yaml` and merged CR state; no proposed tranche is misreported as landed.
8. The per-record 12-section standard and package authority rules from CR-IA-CAT-14 remain intact.
9. Local validation instructions include all required catalogue gates and match CI.
10. No canonical YAML, relationship, classification, identity, allocation or dependency pin changes are introduced.
11. Links to the metamodel, root model, ECF, sibling catalogues and Metamodel Explorer resolve.
12. All applicable documentation and catalogue gates pass with zero findings.

## 9. Implementation notes

- Put detailed diagram guidance and any extended diagrams in `docs/diagrams/README.md`; embed the most useful diagrams directly in the root README or include concise Mermaid blocks there so readers see the architecture without leaving the landing page.
- Prefer diagrams that explain a real relationship over generic enterprise clip-art.
- Use repository names as clickable links in Mermaid node labels where GitHub rendering supports them; also provide a plain Markdown link index for reliable navigation.
- Keep the README informative and current, not a chronological CR log.
- The root README is informative documentation. Normative semantics remain in `dea-metamodel`; allocation remains in `dea-architecture-framework`; ECF remains in `dea-metaframework`; canonical instance data remains in this catalogue's YAML records and generated index.
