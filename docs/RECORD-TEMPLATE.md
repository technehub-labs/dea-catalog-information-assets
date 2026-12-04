# Record README Template (CR-IA-CAT-14)

Reusable 12-section template for every canonical Information Asset record. The worked example at the bottom is the migrated README of the canonical record `dea:information-asset-capability-discovery-views`.

```markdown
# <Canonical Name>

> <The record's `description` field, quoted verbatim — canonical, gate-checked>

## Identity

| Field | Value |
|---|---|
| Id | `<dea:information-asset-...>` |
| Name | <canonical name> |
| Type | InformationAsset |
| Consumption form | report | dashboard | document | feed | other |
| Version | <version> |
| Lifecycle status | <lifecycle_status> |

## Definition

State that the blockquote above is the canonical description. Any explanatory text below it must be marked as non-canonical.

## Business Relevance

Business concern, operational context, and audience — only where evidenced. Otherwise: `Not documented`.

## Information Scope

Subject matter, granularity, boundaries, exclusions — only where evidenced. Otherwise: `Not documented`.

## Consumption and Usage

Consumers, access method, usage scenarios — only where evidenced. The declared consumption form must be preserved. Otherwise: `Partially documented` (form only) or `Not documented`.

## Decision Relevance

Decisions or judgements the asset informs — only where evidenced. Never claim an asset authorises or determines a decision without evidence. Otherwise: `Not documented`.

## Relationships and Dependencies

List each declared relationship as `- `<predicate>` -> `<target_id>``, preserving predicate, source, target, and direction from the YAML. Distinguish asserted / corroborated / pending / not applicable. Never invent endpoints.

## Classification and Handling

The `maps-to` binding(s) with kind and rationale, or the explicit `Deferred:` note with its reason.

## Evidence and Provenance

Evidence sources (kind + reference), rationale, and the admission ladder passage.

## Quality and Limitations

Quality characteristics only where assessed; otherwise `Not assessed` — never imply reliability from silence.

## Ownership and Governance

Functional owner, steward, approval status, review date — from the YAML governance block only.

## Lifecycle and Change

Lifecycle status, version, created/updated, review arrangements — from the YAML; gaps stated explicitly.
```

## Worked example

See the migrated record README: `entities/v1-alpha/ungrounded/c/dea:information-asset-capability-discovery-views/README.md` — traceable to its canonical YAML at `entities/v1-alpha/ungrounded/c/dea:information-asset-capability-discovery-views/dea:information-asset-capability-discovery-views.yaml`.
