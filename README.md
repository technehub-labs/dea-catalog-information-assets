# Information Asset Catalogue

The OpenDEAM Information Asset catalogue defines and documents **information assets**: information given context and form for a specific consuming purpose, such as a report, dashboard, document or feed.

It provides canonical identifiers, grounded records, classification crosswalks, provenance and traceability for information used across enterprise architecture, business processes, capabilities, information governance, analytics and AI-enabled operations.

> **Catalogue principle:** an Information Asset is defined by its consumption purpose, not by its storage medium. The underlying artefact may be persisted, versioned, distributed or retained; this catalogue describes the information asset and its use, not the storage platform itself.

| Catalogue identity | Value |
|---|---|
| Entity | `dea:InformationAsset` (`IA`) |
| OpenDEAM allocation | `dea:entity-information-asset` |
| Layer / building block | L4 / `L4-information-knowledge` |
| Root model pin | OpenDEAM v0.8.0 |
| Metamodel pin | 1.0.0 |
| Shared framework pin | dea-metaframework v2.6.0 |
| Owner | TechNeHub Labs |

Normative semantics are defined by [dea-metamodel](https://github.com/technehub-labs/dea-metamodel); entity allocation is governed by [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework). This README is informative. Canonical instance data is held in record YAML files and generated [CATALOG.yaml](./CATALOG.yaml).

## 1. Information Asset in OpenDEAM

An Information Asset is a consumption-oriented information form with a defined purpose and context. It is distinct from the persistent structure from which information may be derived, the model that specifies information structure, the class used to classify it, and the know-how applied to interpret or use it.

The catalogue owns canonical Information Asset instances. It does not define normative entity semantics or allocate the entity to an architecture layer.

- [Normative Information Asset definition and schema](https://github.com/technehub-labs/dea-metamodel)
- [OpenDEAM root model and allocation](https://github.com/technehub-labs/dea-architecture-framework)
- [Metamodel Explorer: Information Asset](https://technehub-labs.github.io/metamodel/?entity=IA)

## 2. Conceptual Model

This is a domain-boundary view, not a claim that every neighbouring concept has a direct typed relationship to an Information Asset.

```mermaid
flowchart LR
    IM["Information Model\nStructure and semantics"]
    DE["Data Entity\nPersistent data structure"]
    IA["Information Asset\nContextualised, consumable information"]
    IC["Information Class\nSensitivity / regulatory classification"]
    KA["Knowledge Asset\nApplied know-how"]
    BO["Business Object\nReal-world entity of interest"]
    BP["Business Process\nDeclares information inputs / outputs"]

    IA -. "derived-from · conditional" .-> DE
    IA -->|"maps-to"| IC
    BP -->|"produces / consumes where asserted"| IA
    IM ---|"conceptual boundary only"| IA
    KA ---|"conceptual boundary only"| IA
    BO ---|"conceptual boundary only"| IA
```

**Relationship interpretation**

- `maps-to` is asserted by Information Asset records to canonical Information Class targets. The Information Class catalogue validates its counterpart.
- `derived-from` is conditional: it is asserted only when a canonical Data Entity target exists and the record carries the relationship.
- `produces` and `consumes` connect process records and Information Assets where canonical process-IO declarations assert them.
- Information Models, Knowledge Assets and Business Objects are adjacent domain concepts. Their presence here does not assert an unverified typed relationship.

## 3. Catalogue Scope and Boundaries

| Domain concept | Owning repository | Boundary |
|---|---|---|
| Information Asset | **This repository** | Consumption-oriented information instances and evidence |
| Information Class | [dea-catalog-information-classes](https://github.com/technehub-labs/dea-catalog-information-classes) | Classification schemes and instances; this catalogue asserts mapped-side `maps-to` |
| Data Entity | [dea-catalog-data-entities](https://github.com/technehub-labs/dea-catalog-data-entities) | Persistent data structures; lineage only against canonical targets |
| Information Model | [dea-catalog-information-models](https://github.com/technehub-labs/dea-catalog-information-models) | Information structures and semantic models, not consumption assets |
| Knowledge Asset | [dea-catalog-knowledge-assets](https://github.com/technehub-labs/dea-catalog-knowledge-assets) | Explicit and durable applied know-how |
| Business Process | [dea-catalog-business-processes](https://github.com/technehub-labs/dea-catalog-business-processes) | Process declarations that may produce or consume Information Assets |
| Business Capability | [dea-catalog-business-capabilities](https://github.com/technehub-labs/dea-catalog-business-capabilities) | Downstream capability realization references to Information Asset identifiers |

This catalogue is not a file store. Source artefacts remain in their producing systems or repositories; an Information Asset record identifies and describes the information and cites evidence used to substantiate it.

## 4. Catalogue Inventory and Discovery

The generated [CATALOG.yaml](./CATALOG.yaml) is the machine-readable inventory and authoritative source for catalogue counts and record paths. It is regenerated and checked by CI; do not hand-edit it.

At the current committed index:

| Inventory measure | Current value |
|---|---:|
| Canonical Information Assets | **4,198** |
| Canonical entity entries | **4,198** |
| Open change requests | **25** |

These values describe the committed index, not a claim that every proposed admission CR has landed. The change-request register distinguishes proposed work from merged admissions.

**Discovery routes**

- **Structural inventory:** use [`CATALOG.yaml`](./CATALOG.yaml) for canonical IDs, record paths, structural state and catalogue counts.
- **Discovery projection:** use [`DISCOVERY.yaml`](./DISCOVERY.yaml) to search by name and description, filter by consumption form, tags, lifecycle, grounding family and asserted relationship type, and resolve the canonical record path.
- **Discovery guidance:** see [`docs/DISCOVERY.md`](./docs/DISCOVERY.md) for audience-specific discovery routes, local commands and projection semantics.
- **Canonical authority:** always resolve the path and consult the canonical YAML and record README before relying on entity attributes, evidence, governance or relationship semantics. The projection is generated navigation data, not a second source of truth.
- **Governance state:** consult the [change-request register](./change-requests/README.md) and individual CRs.

## 5. Information Asset Record

Each canonical record is a governed package. Canonical YAML is authoritative for identity, attributes, lifecycle and relationship instances. Accompanying documentation explains the record and its evidence; it does not create alternative canonical values.

```mermaid
flowchart TB
    subgraph PKG["Canonical Information Asset package"]
      YAML["<id>.yaml\nCanonical entity data"]
      README["README.md\n12-section explanation"]
      EVID["evidence/README.md\nEvidence navigation"]
      REFS["references/README.md\nRelationship and reference status"]
      ARTS["Optional supporting artefacts\nOnly where governed"]
    end
    YAML -->|"explained by"| README
    YAML -->|"substantiated by"| EVID
    YAML -->|"reference context"| REFS
    EVID -.-> ARTS
    REFS -.-> ARTS
```

The 12-section record README contract is defined in [RECORD-STANDARD.md](./docs/RECORD-STANDARD.md) and [RECORD-TEMPLATE.md](./docs/RECORD-TEMPLATE.md). Do not add a parallel package manifest that duplicates canonical YAML attributes.

## 6. Relationships, Classification and Traceability

Relationships are asserted in canonical record YAML using the relationship-instance contract. Preserve predicate, source, target and direction exactly as declared.

| Relationship / reference | Direction and meaning | Assertion rule |
|---|---|---|
| `maps-to` | Information Asset → Information Class | Record carries mapped-side assertion; target must be a canonical class |
| `derived-from` | Information Asset → Data Entity | Assert only when the canonical Data Entity target exists |
| `produces` | Business Process → Information Asset | Assert where declared by canonical process-IO source |
| `consumes` | Business Process → Information Asset | Assert where declared by canonical process-IO source |
| `realization.information` | Business Capability → Information Asset identifier | Downstream consumer reference, not a relationship instance owned here |

The Information Class crosswalk is two-sided: Information Asset records carry `maps-to`; the class catalogue validates its counterpart and crosswalk inbox. A dependency pin or repository link does not, by itself, establish an entity-level relationship.

Evidence and provenance are part of admission. Each admitted record must cite a verifiable producing source and explain why that evidence supports admission.

## 7. How the Catalogue Is Used

- **Enterprise and solution architecture:** identify information outputs and their consuming purpose across architecture domains.
- **Process and operating-model analysis:** trace declared process inputs and outputs to the information assets they consume or produce.
- **Capability realization:** resolve information identifiers referenced by business capability realization declarations.
- **Information governance:** understand classification assertions, ownership, stewardship and evidence.
- **Analytics and reporting:** distinguish a consumption-ready information asset from the underlying data structure or information model.
- **AI-enabled and agentic operations:** identify governed information inputs and outputs referenced by procedures, agents and execution records.

These are supported use contexts, not claims that a particular runtime integration or production deployment exists. Consumers must resolve canonical records and apply relevant access, quality, privacy and security controls in their own authority domains.

## 8. Repository Architecture

OpenDEAM separates root-model authority, semantic authority, catalogue instances and shared framework conventions. The Enterprise Concept Framework (ECF) and shared catalogue tooling are orthogonal to the root-model hierarchy; ECF is not an additional architecture layer.

```mermaid
flowchart TB
    RM["dea-architecture-framework\nT0 · Root model authority"]
    MM["dea-metamodel\nT1 · Entity and relationship semantics"]
    MF["dea-metaframework\nECF + shared catalogue conventions/tooling\nOrthogonal"]
    IA["dea-catalog-information-assets\nT2 · Canonical Information Asset instances"]
    IC["dea-catalog-information-classes\nT2 · Information Class instances"]
    DE["dea-catalog-data-entities\nT2 · Data Entity instances"]
    IM["dea-catalog-information-models\nT2 · Information Model instances"]
    KA["dea-catalog-knowledge-assets\nT2 · Knowledge Asset instances"]
    BP["dea-catalog-business-processes\nProcess declarations"]
    BC["dea-catalog-business-capabilities\nDownstream capability consumer"]

    RM -->|"allocates IA entity"| IA
    MM -->|"defines IA semantics and schema"| IA
    MF -. "shared conventions / toolchain pin" .-> IA
    IA -->|"maps-to crosswalk"| IC
    IA -. "conditional derived-from lineage" .-> DE
    BP -->|"produces / consumes where asserted"| IA
    BC -->|"realization.information references"| IA
    IM ---|"peer domain catalogue"| IA
    KA ---|"peer domain catalogue"| IA
```

**Authority and dependency interpretation**

- The root model owns architecture allocation. The metamodel owns normative entity and relationship semantics.
- This catalogue pins the root model, metamodel and metaframework; `dependencies.yaml` also declares Information Class and Business Capability catalogue references.
- The Information Class crosswalk, process-IO declarations and capability realization references are distinct contracts. They must not be collapsed into a generic “depends on” edge.
- Data Entity lineage is conditional on canonical target availability. Information Model and Knowledge Asset are peer domain catalogues, not asserted typed relationships.
- Repository-level dependencies are not equivalent to relationships between entity instances.

## 9. Repository Structure

| Path | Purpose |
|---|---|
| `metamodel-pointer.yaml` | Catalogue identity and root-model allocation pointer |
| `dependencies.yaml` | Upstream pins and declared catalogue references |
| `CATALOG.yaml` | Generated catalogue inventory; never hand-edit |
| `entities/v1-alpha/` | Canonical Information Asset record packages |
| `schemas/` | Entity and relationship-instance schema projections and fixtures |
| `docs/FOUNDATIONS.md` | Catalogue scope, admission method and decisions |
| `docs/RECORD-STANDARD.md` | Per-record documentation contract |
| `docs/RECORD-TEMPLATE.md` | Worked record documentation template |
| `docs/diagrams/` | Extended architecture and lifecycle diagrams |
| `scripts/` | Catalogue validation and generation gates |
| `classifications/` | Classification support artefacts |
| `contributions/` | Discovery, assessment and admission support material |
| `change-requests/` | Governed change history and proposals |
| `.github/workflows/` | CI validation and upstream allocation checks |

## 10. Validation and Quality Assurance

Run the catalogue gates locally from the repository root. This sequence reflects `.github/workflows/validate-catalogue.yml` and `.github/workflows/validate-authorship.yml`.

```bash
python3 -m pip install pyyaml jsonschema referencing

# 1. Parse YAML and JSON
python3 scripts/check_parse.py

# 2. Validate the catalogue pointer
python3 scripts/check_pointer.py

# 3. Check records-directory posture
python3 scripts/check_record_posture.py

# 4. Verify generated index freshness and strict structure
python3 scripts/regenerate_catalog.py --check --schema catalog-index-schema/catalog-index-schema.json
python3 scripts/check_catalog_index.py --strict --schema catalog-index-schema/catalog-index-schema.json

# 5. Validate schema projection and canonical records
python3 scripts/check_schema.py

# 6. Validate the 12-section record documentation
python3 scripts/check_record_documentation.py

# 7. Validate entity package structure and navigation (CR-38)
python3 scripts/check_entity_packages.py

# 8. Validate the Information Class crosswalk
python3 scripts/check_crosswalk.py

# 8. Validate authorship cardinal rules
python3 scripts/check_authorship.py --strict
```

The allocation workflow additionally validates `metamodel-pointer.yaml` against [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework) at v0.8.0. CI runs that reusable upstream workflow; it is not replaced by the local script sequence above.

## 11. Governance and Contributions

Changes to canonical records, relationships, classifications, schemas, dependencies or catalogue policy require a change request in this repository. Canonical record changes must regenerate `CATALOG.yaml` in the same PR and pass applicable validation gates.

- Start with [CONTRIBUTING.md](./CONTRIBUTING.md).
- Review [FOUNDATIONS.md](./docs/FOUNDATIONS.md) for scope and admission rules.
- Follow [RECORD-STANDARD.md](./docs/RECORD-STANDARD.md) for per-record documentation.
- Register and track work in [change-requests/](./change-requests/README.md).

A proposed CR or discovery candidate is not canonical until its admission change is merged. Evidence maturity (candidate, corroborated, reviewed, canonical) is an admission ladder and must not be confused with the record's `lifecycle_status`.

## 12. Related Repositories and Resources

| Resource | Authority / purpose |
|---|---|
| [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework) | OpenDEAM root model and entity allocation |
| [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) | Normative entity, relationship and schema semantics |
| [dea-metaframework](https://github.com/technehub-labs/dea-metaframework) | ECF and shared catalogue conventions/tooling |
| [dea-catalog-information-classes](https://github.com/technehub-labs/dea-catalog-information-classes) | Information Class catalogue and crosswalk counterpart |
| [dea-catalog-data-entities](https://github.com/technehub-labs/dea-catalog-data-entities) | Data Entity catalogue and potential lineage targets |
| [dea-catalog-information-models](https://github.com/technehub-labs/dea-catalog-information-models) | Information Model catalogue |
| [dea-catalog-knowledge-assets](https://github.com/technehub-labs/dea-catalog-knowledge-assets) | Knowledge Asset catalogue |
| [dea-catalog-business-processes](https://github.com/technehub-labs/dea-catalog-business-processes) | Process declarations and process-IO grounding |
| [dea-catalog-business-capabilities](https://github.com/technehub-labs/dea-catalog-business-capabilities) | Downstream capability realization consumer |
| [Metamodel Explorer](https://technehub-labs.github.io/metamodel/?entity=IA) | Browse the Information Asset metamodel entity |

## 13. Status and Change History

The catalogue is populated and maintained through governed change requests. The committed generated index is the current inventory source; the CR register is the source for admission history and proposal status.

- Current index: **4,198 canonical Information Assets** and **25 open change requests** as recorded in committed `CATALOG.yaml`.
- Current admission and proposal state: [change-request register](./change-requests/README.md).
- Catalogue method: [FOUNDATIONS.md](./docs/FOUNDATIONS.md).
- Record documentation contract: [RECORD-STANDARD.md](./docs/RECORD-STANDARD.md).

This is a current-state pointer, not a chronological implementation log. Detailed decisions and implementation history remain in individual change requests.
