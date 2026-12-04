# Shard `f`

Shard bucket for record slugs starting with `f`. The shard key is the
first character of the id`s slug (the id minus the `dea:information-asset-`
prefix); digit-leading slugs live in `0-9/` (CR-IA-CAT-11, following the
dea-catalog-metrics CR-MET-024 layout). The path stays derivable from the id
alone: `entities/v1-alpha/<shard>/<dea:information-asset-...>/<dea:information-asset-...>.yaml`.
