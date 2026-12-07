# Information Asset Catalogue Diagrams

These diagrams supplement the repository landing page. They are informative views of repository contracts and catalogue procedures; they do not define or extend OpenDEAM semantics.

## Diagram A — Repository authority and dependency architecture

The root model owns architecture allocation; the metamodel owns entity and relationship semantics; catalogues own canonical instances. The Enterprise Concept Framework and shared catalogue tooling are orthogonal to the root-model hierarchy.

```mermaid
flowchart TB
    RM["dea-architecture-framework · T0\nRoot model and allocation authority"]
    MM["dea-metamodel · T1\nNormative entity / relationship semantics"]
    MF["dea-metaframework · Orthogonal\nECF and shared catalogue conventions"]
    IA["dea-catalog-information-assets · T2\nCanonical Information Asset instances"]
    IC["dea-catalog-information-classes · T2"]
    DE["dea-catalog-data-entities · T2"]
    IM["dea-catalog-information-models · T2"]
    KA["dea-catalog-knowledge-assets · T2"]
    BP["dea-catalog-business-processes"]
    BC["dea-catalog-business-capabilities · Consumer"]

    RM -->|"allocates"| IA
    MM -->|"defines semantics / schema"| IA
    MF -.->|"toolchain and convention pin"| IA
    IA -->|"maps-to"| IC
    IA -.->|"conditional derived-from"| DE
    BP -->|"produces / consumes where asserted"| IA
    BC -->|"realization.information"| IA
    IM ---|"peer domain catalogue"| IA
    KA ---|"peer domain catalogue"| IA
```

## Diagram B — Information Asset conceptual boundary

```mermaid
flowchart LR
    DE["Data Entity\nPersistent structure"]
    IA["Information Asset\nConsumption-oriented information"]
    IC["Information Class\nClassification target"]
    BP["Business Process\nProcess IO declaration"]
    IM["Information Model\nStructure and semantics"]
    KA["Knowledge Asset\nApplied know-how"]
    BO["Business Object\nReal-world entity"]

    IA -.->|"derived-from · conditional"| DE
    IA -->|"maps-to"| IC
    BP -->|"produces / consumes · asserted IO"| IA
    IM ---|"conceptual boundary only"| IA
    KA ---|"conceptual boundary only"| IA
    BO ---|"conceptual boundary only"| IA
```

Only the labelled typed relationship examples are intended as semantic assertions. Dashed peer/boundary lines are conceptual annotations, not predicates in the metamodel.

## Diagram C — Cross-catalogue repository relationship map

```mermaid
flowchart LR
    IA["Information Asset catalogue"]
    IC["Information Class catalogue"]
    DE["Data Entity catalogue"]
    BP["Business Process catalogue"]
    BC["Business Capability catalogue"]
    IM["Information Model catalogue"]
    KA["Knowledge Asset catalogue"]

    IA -->|"maps-to assertions"| IC
    IA -.->|"derived-from · only if target is canonical"| DE
    BP -->|"produces / consumes assertions"| IA
    BC -->|"realization.information references"| IA
    IM ---|"peer domain boundary"| IA
    KA ---|"peer domain boundary"| IA
```

The relationship directions above reflect the canonical record pattern: the Information Asset record is the source of `maps-to` and any `derived-from` assertion; process records are the source of process-IO assertions; the capability catalogue is the consumer of Information Asset identifiers.

| Repository | Relationship to this catalogue | Evidence / interpretation |
|---|---|---|
| `dea-architecture-framework` | Allocates the Information Asset entity | `metamodel-pointer.yaml`; allocation validation workflow |
| `dea-metamodel` | Defines entity and relationship semantics | `dependencies.yaml`; schema projection contract |
| `dea-metaframework` | Supplies ECF and shared catalogue conventions/tooling | `dependencies.yaml` metaframework pin |
| `dea-catalog-information-classes` | Classification crosswalk counterpart | `dependencies.yaml`; `maps-to` record assertions |
| `dea-catalog-data-entities` | Potential lineage target catalogue | `derived-from` only when a canonical target is asserted |
| `dea-catalog-business-processes` | Declares process inputs and outputs | Process-IO evidence paths and canonical `produces` / `consumes` records |
| `dea-catalog-business-capabilities` | Downstream consumer of IA identifiers | `dependencies.yaml`; `realization.information` references |
| `dea-catalog-information-models` | Peer domain catalogue | Domain boundary; no entity relationship implied |
| `dea-catalog-knowledge-assets` | Peer domain catalogue | Domain boundary; no entity relationship implied |

Repository dependency and entity relationship graphs are different views. A repository pin is not a typed relationship between records.

## Diagram D — Canonical Information Asset record package

```mermaid
flowchart TB
    YAML["<id>.yaml\nCanonical record"]
    README["README.md\n12-section explanatory record"]
    EVID["evidence/README.md\nEvidence navigation"]
    REFS["references/README.md\nDeclared relationship navigation"]
    SUPPORT["Optional supporting artefacts\nGoverned when present"]

    YAML -->|"authoritative values"| README
    YAML -->|"evidence pointers"| EVID
    YAML -->|"relationship declarations"| REFS
    EVID -.-> SUPPORT
    REFS -.-> SUPPORT
```

Canonical YAML remains authoritative. README, evidence and references files explain or substantiate the canonical record; they are not alternate sources of canonical attributes.

## Diagram E — Evidence and admission lifecycle

```mermaid
flowchart LR
    C["Candidate\nProposed from a source"]
    V["Corroborated\nSource verified"]
    R["Reviewed\nSteward review"]
    K["Canonical\nAdmitted by merged CR"]

    C -->|"verify producing source"| V
    V -->|"review against foundations and record standard"| R
    R -->|"CR-controlled admission"| K
```

This evidence ladder is distinct from entity `lifecycle_status` (proposed, planned, active, deprecated or retired). Evidence/admission history and operational lifecycle state must not be conflated.

## Diagram F — Information Assets mapped to the ECF

Adapted from the `dea-catalog-business-processes` ECF publication scheme (Domain × Lifecycle Stage → cell), delivered as a consumable, referenceable report view rather than an inline flowchart: the generated, self-contained report at [`docs/ecf-map.html`](./ecf-map.html). The grid reports numbers only; each cell count is a selectable link that opens a modal card laying out that cell's Information Assets grouped by consumption form. Printing the page yields the numbers-only A1-landscape poster. Regenerate with `python3 scripts/generate_ecf_map.py`; it reads the committed `DISCOVERY.yaml` and embeds all data — no network resources.

```text
ECF Cell

Domain
   ×
Lifecycle Stage
   │
   ▼
Information Asset coverage
```

Cell counts below are process-grounded Information Assets plus the one ECF-cell capability asset per cell (values from the committed `CATALOG.yaml`; the map is an informative navigation view, not a normative semantic):

| Domain \ Stage | conceive | design | build | activate | operate | improve | retire | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| pr · Party & Relationship | 54 | 81 | 3 | 3 | 32 | 30 | 29 | 232 |
| ao · Agency & Organization | 107 | 138 | 80 | 29 | 162 | 135 | 28 | 679 |
| eo · Enablement & Operations | 106 | 138 | 133 | 29 | 246 | 131 | 29 | 812 |
| fa · Finance & Accounting | 28 | 108 | 106 | 29 | 212 | 81 | 29 | 593 |
| ge · Governance & Existence | 58 | 81 | 79 | 28 | 109 | 82 | 31 | 468 |
| pv · Product & Value | 80 | 84 | 106 | 28 | 85 | 82 | 28 | 493 |
| sd · Strategy & Direction | 106 | 109 | 103 | 29 | 111 | 81 | 47 | 586 |
| **Total** | **539** | **739** | **610** | **175** | **957** | **622** | **221** | **3,863** |

Reading the grid: 3,863 of 4,198 canonical assets carry an assertable ECF coordinate (3,814 `process/<domain>-<stage>/` records plus 49 ECF-cell capability assets, one per cell). The remaining 335 assets — `metric/` (200), `capability/c/` (91) and `ungrounded/` (44) — have no canonical process grounding and therefore no ECF coordinate; per `docs/RECORD-STANDARD.md` an ECF coordinate is never inferred from the path alone. `operate` is the heaviest stage (957) and `eo` the largest domain (812).
