# CR-IA-CAT-12: Grounding-Based Entities Layout

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-12 |
| **Title** | Organize `entities/v1-alpha/` by primary grounding family (`process/<domain>-<stage>/`, `ungrounded/<first-char>/`), superseding the CR-IA-CAT-11 first-char shards |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalog bring-up (unblocks capabilities U-2) |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-11 |
| **Trigger** | CR-IA-CAT-11 sharded by first slug character, but the CR-IA-CAT-09 queue is not evenly distributed by first char (p-shard would hold ~3,879 of 5,971 candidates at full admission — still over GitHub's 999-entry-per-folder rendering limit). Organizing by the record's primary grounding fixes both the limit and navigability. |

## 1. Executive summary

Adopt a grounding-family layout: `entities/v1-alpha/<grounding-family>/<sub-shard>/<id>/<id>.yaml`.

- **`process/<domain>-<stage>/`** — records grounded to a Business Process via `produces`/`consumes`; sub-shard is the source process's ECF cell, the same `<domain>-<stage>/` convention as dea-catalog-business-processes. Holds the 14 domain deliverable aggregates today; at full queue scale the ~3,879 process-grounded candidates spread across 49 cells (~79/cell — under 999).
- **`ungrounded/<first-char>/`** — records with no canonical grounding target yet (maps-to classification only, or meta assets); sub-shard keeps the dea-catalog-metrics CR-MET-024 first-char rule (digits in `0-9/`) as the fallback. Holds 44 records today. Records move families in a later CR when a canonical `derived-from`/`represents` target lands (e.g. once dea-catalog-data-entities populates).
- **Classification (`maps-to`) is never a layout basis** (D-5): 5,818 of 5,971 queue candidates propose `internal`, which would create one oversized bucket and conflate sensitivity with identity.

All 58 canonical records are moved with `git mv` (history preserved); family and leaf-shard READMEs document the rule; `list_subtrees` in the regenerator and index checker now recognize entity subtrees at any depth by their `dea:`-prefixed directory name. CATALOG.yaml paths regenerate; counts unchanged (58 canonical, open CR count +1).

## 2. Changes

1. `entities/v1-alpha/process/{ao,eo,fa,ge,pr,pv,sd}-operate/<id>/` — 14 deliverable records.
2. `entities/v1-alpha/ungrounded/<a|b|c|m|p|r|s|t>/<id>/` — 44 records.
3. READMEs at family level and per leaf shard.
4. `scripts/regenerate_catalog.py`, `scripts/check_catalog_index.py`: depth-agnostic subtree discovery; stale `shard_for` helper removed.
5. `docs/RECORD-STANDARD.md`, `README.md` updated; README record links repointed.
6. `CATALOG.yaml` regenerated (path fields + open_change_requests 2 -> 3).

## 3. Out of scope

- Admitting discovery-queue candidates; assigning ECF coordinates to IA records (ECF conformance is a ratified, metamodel-governed property of process/capability entities, not of information assets — see CR-IA-CAT-03 §3).
- Record content, ids, or the catalog-index schema (path pattern already admits any depth).
- Creating `data-entity/`, `capability/`, `metric/` families — they appear when the first record grounds to those targets.

## 4. Acceptance criteria

1. Every record resolves under exactly one family; `process/` sub-shards are ECF cells, `ungrounded/` sub-shards are first-char buckets.
2. All gates print `Findings: 0`; authorship CONFORMANT; `regenerate_catalog.py --check` reports CATALOG.yaml current.
3. CATALOG.yaml diff touches only `path` fields and the open-CR count; entity counts unchanged (58 canonical).
4. Largest directory under `entities/v1-alpha/` is far below 999 now, and the scheme stays below 999 at full queue scale (process cells ~79 each; ungrounded fallback splits further by first char as needed).
