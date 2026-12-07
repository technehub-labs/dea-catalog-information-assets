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

Adapted from the `dea-catalog-business-processes` ECF matrix scheme (Domain × Lifecycle Stage → cell). Each cell shows the canonical Information Assets whose storage grounding places them in that cell: `process/<domain>-<stage>/` records, plus one ECF-cell capability asset per cell (49 total, shown in the row totals as `+1`). Cell values are record counts from the committed `CATALOG.yaml`; the grid is an informative navigation view, not a normative semantic.

```text
ECF Cell

Domain
   ×
Lifecycle Stage
   │
   ▼
Information Asset coverage
```

```mermaid
flowchart TB
    subgraph PR["pr · Party & Relationship — 225 process (+1 cell asset)"]
        direction LR
        PR1["conceive · 53"] --> PR2["design · 80"] --> PR3["build · 2"] --> PR4["activate · 2"] --> PR5["operate · 31"] --> PR6["improve · 29"] --> PR7["retire · 28"]
    end
    subgraph AO["ao · Agency & Organization — 672 process (+1 cell asset)"]
        direction LR
        AO1["conceive · 106"] --> AO2["design · 137"] --> AO3["build · 79"] --> AO4["activate · 28"] --> AO5["operate · 161"] --> AO6["improve · 134"] --> AO7["retire · 27"]
    end
    subgraph EO["eo · Enablement & Operations — 805 process (+1 cell asset)"]
        direction LR
        EO1["conceive · 105"] --> EO2["design · 137"] --> EO3["build · 132"] --> EO4["activate · 28"] --> EO5["operate · 245"] --> EO6["improve · 130"] --> EO7["retire · 28"]
    end
    subgraph FA["fa · Finance & Accounting — 586 process (+1 cell asset)"]
        direction LR
        FA1["conceive · 27"] --> FA2["design · 107"] --> FA3["build · 105"] --> FA4["activate · 28"] --> FA5["operate · 211"] --> FA6["improve · 80"] --> FA7["retire · 28"]
    end
    subgraph GE["ge · Governance & Existence — 461 process (+1 cell asset)"]
        direction LR
        GE1["conceive · 57"] --> GE2["design · 80"] --> GE3["build · 78"] --> GE4["activate · 27"] --> GE5["operate · 108"] --> GE6["improve · 81"] --> GE7["retire · 30"]
    end
    subgraph PV["pv · Product & Value — 486 process (+1 cell asset)"]
        direction LR
        PV1["conceive · 79"] --> PV2["design · 83"] --> PV3["build · 105"] --> PV4["activate · 27"] --> PV5["operate · 84"] --> PV6["improve · 81"] --> PV7["retire · 27"]
    end
    subgraph SD["sd · Strategy & Direction — 579 process (+1 cell asset)"]
        direction LR
        SD1["conceive · 105"] --> SD2["design · 108"] --> SD3["build · 102"] --> SD4["activate · 28"] --> SD5["operate · 110"] --> SD6["improve · 80"] --> SD7["retire · 46"]
    end
```

Reading the grid: rows are ECF domains, nodes within a row follow the lifecycle stage order (conceive → design → build → activate → operate → improve → retire), and values are process-grounded Information Asset counts per cell (3,814 total across the 49 cells, plus 49 ECF-cell capability assets = 3,863 of 4,198 canonical assets with an assertable ECF coordinate). The remaining 335 assets — `metric/` (200), `capability/c/` (91) and `ungrounded/` (44) — have no canonical process grounding and therefore no ECF coordinate; per `docs/RECORD-STANDARD.md` an ECF coordinate is never inferred from the path alone. `operate` is the heaviest stage (950) and `eo` the largest domain (805).
