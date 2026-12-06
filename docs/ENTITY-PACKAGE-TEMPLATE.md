# Entity Package Supporting-Artefact Template (CR-IA-CAT-38)

This template is for an **optional supporting component**, not a replacement for the mandatory entity root README. Use it only when a component has passed the CR-IA-CAT-38 admission test.

## A. Component README template

Copy and complete the following structure. Remove inapplicable rows only when the metadata applicability decision is clear; otherwise state the appropriate unknown status.

```markdown
# <Component title>

> **Status:** <Verified source pointer | Reviewed | Pending validation | Draft | Not assessed>

## Associated Information Asset

| Field | Value |
|---|---|
| Canonical Information Asset ID | `<canonical-id>` |
| Component type | <specification reference / usage guide / example / diagram / governance artefact / retained evidence> |
| Purpose | <consumer problem this component addresses> |
| Authority class | <Canonical source / Approved supporting artefact / Derived explanation / Illustrative example / Draft or assessment> |
| Component status | <precise state> |

## Source and authority

| Metadata | Value |
|---|---|
| Source repository/system | <owner/repository or system name; otherwise Not documented> |
| Exact source path/URI | <stable path or URI; otherwise Not documented> |
| Source canonical ID | <canonical ID; otherwise Not applicable with reason> |
| Source version/release | <value; otherwise Not documented> |
| Source lifecycle/status | <value; otherwise Not documented> |
| Source author/owner/maintainer | <verified value; otherwise Not documented> |
| Verification state/date | <what was checked and when> |
| Rights/licence/redistribution | <verified status; otherwise Not assessed> |

## Content and use

<Explain what this component provides. Distinguish source facts from package-authored explanation. Do not duplicate canonical YAML or another authoritative source.>

## Authority boundary

<State which source owns the facts, specification, policy or relationship assertions. State what this component does not own or certify.>

## Limitations and unresolved matters

- <Known discrepancy, access limitation, unknown metadata, review dependency, or "None identified in this review".>

## Maintenance

<State who or what should trigger review, what source changes require updating this component, and how the change will be reviewed.>
```

## B. Package-root navigation snippets

Do not add or reorder entity README headings. Place links within the existing CR-IA-CAT-14 sections.

### Consumption and Usage

```markdown
<status>: <brief evidence-based statement of how the asset is consumed>.

- Usage guidance: [<title>](./usage/README.md) — <scope and status>.
- Examples: [<title>](./examples/README.md) — <actual or synthetic; scope>.
```

Include only links for components that exist. Do not add empty-directory links.

### Evidence and Provenance

```markdown
Evidence index: [Evidence and source navigation](./evidence/README.md).

- Specification reference: [<title>](./specification/README.md) — <authority class and status>.
- Retained source material: [<title>](./evidence/sources/<file>) — <retention basis and rights status>.
```

The evidence index remains the authoritative package-level list of evidence sources. Do not duplicate its full contents in the root README.

### Relationships and Dependencies

```markdown
Canonical relationship instances are declared only in the entity YAML. See [References](./references/README.md) for navigation and external source links. Pending or unsupported relationships are identified explicitly and are not represented as asserted edges.
```

## C. Component-specific authoring notes

| Component | Additional content expected |
|---|---|
| `specification/` | Identify the contract owner, exact source and version. State whether the page is a pointer or a locally authored approved specification. Never copy a canonical formula/schema merely for convenience. |
| `usage/` | State intended consumer only when evidenced, access route only when confirmed, prerequisites, constraints and escalation/owner source. |
| `examples/` | Label actual versus synthetic, identify input/source basis, state assumptions and limitations, and avoid exposing sensitive data. |
| `diagrams/` | Provide legend, scope, source references and review state. Identify proposed or unverified edges visually and in text; never imply they are canonical relationships. |
| `governance/` | Identify approval authority, status, effective/review dates and scope. Distinguish policy, control, assessment and proposal. |
| `evidence/sources/` | Record source identity, retention rationale, rights/access basis and review/expiry trigger. Prefer a link when retention is not justified. |

## D. Admission checklist

- [ ] A specific consumer need is documented.
- [ ] The source or authoring basis is identifiable and resolvable.
- [ ] The component's authority class and status are explicit.
- [ ] Required and conditional metadata are handled without invented values.
- [ ] The component does not duplicate or contradict canonical entity facts.
- [ ] Any asserted relationship or domain claim is traceable to an authoritative source.
- [ ] The entity root README and the appropriate evidence/references index link to the component.
- [ ] Rights, access and retention constraints have been assessed where applicable.
- [ ] Semantic review is recorded where the component interprets domain meaning.
- [ ] No empty optional directory or placeholder has been created.
