# CR-IA-CAT-11: Sharded Entities Layout

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-11 |
| **Title** | Shard `entities/v1-alpha/` by first slug character (dea-catalog-metrics CR-MET-024 convention) |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue (L4 Information & Knowledge) |
| **Programme** | Information Asset catalog bring-up (unblocks capabilities U-2) |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Author** | Emmanuel A. Otchere |
| **Date** | 2026-12-04 |
| **Depends on** | CR-IA-CAT-09, CR-IA-CAT-10 |
| **Trigger** | GitHub renders at most 999 entries per directory. The CR-IA-CAT-09 discovery queue holds 5,971 candidates; admitting them under the flat `entities/v1-alpha/<id>/` layout would exceed the rendering limit and make the catalog unnavigable. Sibling catalogs already solve this: dea-catalog-metrics shards `entities/v1-alpha/<shard>/<id>/` (CR-MET-024), dea-catalog-business-processes shards by `<domain>-<stage>/`. |

## 1. Executive summary

Adopt the metrics-catalog sharding convention for this catalog: `entities/v1-alpha/<shard>/<id>/<id>.yaml`, where `<shard>` is the first character of the id's slug (the id minus the `dea:information-asset-` prefix); digit-leading slugs go to `0-9/`. All 58 canonical records are moved (git mv, history preserved); each shard gets a README.md documenting the rule. The regenerator is made shard-aware (paths derived from the subtree's actual location; legacy flat subtrees still recognized). CATALOG.yaml paths regenerate to the sharded form; counts unchanged (58 canonical, 1 open CR).

## 2. Changes

1. `entities/v1-alpha/<id>/` -> `entities/v1-alpha/<shard>/<id>/` for all 58 records (10 shards in use: a, b, c, e, f, g, m, p, r, s, t), plus a `README.md` per shard.
2. `scripts/regenerate_catalog.py`: `list_subtrees` walks shard directories (top-level `dea:*` dirs still treated as legacy entity subtrees); `infer_state`/`entity_path_for` build repo-relative paths from the subtree location instead of assuming flat layout; new `shard_for()` helper encodes the shard rule.
3. `docs/RECORD-STANDARD.md` and `README.md` updated to the sharded path form; README record links repointed.
4. `CATALOG.yaml` regenerated (path fields only; counts and last_modified unchanged).

## 3. Out of scope

- Admitting any discovery-queue candidate (still per-tranche landing CRs after CR-IA-CAT-10).
- Changing record content, ids, or the catalog-index schema (its `path` pattern `^entities/v1-alpha/.+` already admits sharded paths).
- Gate scripts `check_schema.py` / `check_record_posture.py` / `check_record_documentation.py` / `check_crosswalk.py`: unchanged — they already glob `entities/v1-alpha/**/*.yaml` recursively.

## 4. Acceptance criteria

1. Every record resolves at `entities/v1-alpha/<shard>/<id>/<id>.yaml` with `<shard>` derived from the id alone.
2. All gates print `Findings: 0`; authorship gate CONFORMANT; `regenerate_catalog.py --check` reports CATALOG.yaml current.
3. CATALOG.yaml diff touches only `path` fields (and the open-CR count), never counts of entities.
4. Max entries in any single directory under `entities/v1-alpha/` stays well under 999 at the current 58 records and scales with the 5,971-candidate queue (~230 records/shard at full admission).
