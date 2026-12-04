# Family `ungrounded`

Records with no canonical grounding target yet (only a `dea:maps-to`
classification crosswalk, or meta assets). Sub-shards are the first character
of the id slug (digits in `0-9/`), the dea-catalog-metrics CR-MET-024 rule,
kept as the fallback so every directory stays under GitHub`s 999-entry
rendering limit (CR-IA-CAT-12). When a record gains a canonical grounding
(e.g. `derived-from` once dea-catalog-data-entities populates), it moves to
the matching family in a later CR. Path form:
`entities/v1-alpha/ungrounded/<shard>/<dea:information-asset-...>/<dea:information-asset-...>.yaml`.
