# Record Documentation Standard (CR-IA-CAT-03)

Every canonical Information Asset record must satisfy this standard. Gate 6 (`scripts/check_record_documentation.py`) enforces the machine-checkable subset; steward review enforces the rest.

## 1. Record file

One record per subtree: `entities/v1-alpha/<grounding-family>/<sub-shard>/<id>/<id>.yaml`, where `<id>` is the full canonical id (e.g. `dea:information-asset-capability-catalog-integrity-report`), per CR-IA-CAT-12. The family is the record's primary grounding — `process/` (sub-shard = the source process's ECF cell `<domain>-<stage>/`, the dea-catalog-business-processes convention) or `ungrounded/` (sub-shard = first slug character, digits in `0-9/`, the dea-catalog-metrics CR-MET-024 rule) until a canonical `derived-from`/`represents` target exists. Classification (`maps-to`) is never a layout basis (D-5). The layout keeps every directory under GitHub's 999-entry rendering limit at full discovery-queue scale. The schema (CR-IA-CAT-02) governs the field set. Standard obligations beyond the schema:

1. `name` is the asset's real name as consumers know it (title case), not a slug expansion.
2. `description` states what the asset gives context and form **to**, for whom, and in what consuming purpose — one to three sentences. It must not merely restate the name.
3. `consumption_form` names the form; `other` requires a rationale in the record's README.
4. `evidence.sources` cites at least one source that verifiably exists: a `repository-path` source carries `owner/repo:path` form; a `system-of-record` source names the system; a `published-document` source names the document.
5. `evidence.rationale` says why these sources justify admission (corroboration, not assertion).
6. `provenance.ladder_passage` records the passage to canonical with dates (quoted strings) and authorship-bearing actors (`Emmanuel A. Otchere` or `TechNeHub Labs`).
7. `governance.functional_owner` and `steward` are authorship-bearing fields (AUT rules apply).
8. Classification: either at least one `maps-to` relationship instance targeting a canonical `dea:information-class-*` id (with `mapping`, `rationale`, and `provenance`), or an explicit deferral note in the README with a reason.

## 2. YAML conventions

House lessons, gate-relevant:

- Dates are single-quoted (`'2026-10-29'`) so they stay strings through `yaml.safe_load`.
- Prose with apostrophes uses single quotes with `''` escaping, or double quotes when the prose contains a colon.
- Ids, paths, and enums are plain scalars.

## 3. Per-record README (enriched 12-section contract, CR-IA-CAT-14)

Each record subtree carries `README.md` with the title, the verbatim canonical description blockquote, and exactly these twelve sections, in order:

```markdown
# <Name>

> <the record's description, quoted verbatim — canonical; Gate 6 checks exact match>

## Identity
## Definition
## Business Relevance
## Information Scope
## Consumption and Usage
## Decision Relevance
## Relationships and Dependencies
## Classification and Handling
## Evidence and Provenance
## Quality and Limitations
## Ownership and Governance
## Lifecycle and Change
```

Rules (CR-IA-CAT-14 §2/§5): the YAML record and `CATALOG.yaml` remain canonical — READMEs are explanatory and must never introduce alternative canonical values. Relationship sections must preserve predicate, source, target, and direction exactly as declared in the YAML. Every section communicates its evidence state using the status vocabulary: **Documented** / **Partially documented** / **Pending validation** / **Not documented** / **Not assessed** / **Not applicable** (the latter requires a rationale). Missing information is stated as such; it is never replaced by an assumption. Classification deferrals remain visible and are not silently resolved. A worked example traceable to a canonical record lives in `docs/RECORD-TEMPLATE.md`.

## 4. Machine checks (Gate 6)

1. Every canonical record has a sibling `README.md`.
2. The README carries the twelve required section headings, in the prescribed order (CR-IA-CAT-14).
3. The definition blockquote equals the record's `description` (first blockquote in the file).
4. The record has non-empty `evidence.rationale` and at least one source of a known `kind`.
5. Either a `maps-to` instance exists or the README's Classification and Handling section contains a deferral marker (`Deferred:` prefix line).
6. README Identity carries the canonical id, name, and declared consumption form, matching the YAML record.
7. Every declared relationship (predicate and target id) is preserved in the Relationships and Dependencies section.

## 5. Change discipline

Record changes land through CRs; a record edit regenerates `CATALOG.yaml` in the same PR. Retired records move to the subtree's `retired/` directory with a CR note, never deleted.
