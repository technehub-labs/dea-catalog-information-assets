# Specification Reference: 3 D Secure Pass Rate

This optional component provides a stable, package-level navigation point to the authoritative measure specification used by this Information Asset. It is a source reference, not a second metric definition.

## Associated Information Asset

| Field | Value |
|---|---|
| Canonical Information Asset ID | `dea:information-asset-metric-measure-3-d-secure-pass-rate` |
| Component type | Specification reference |
| Component status | Verified source pointer |
| Authority class | Canonical source pointer |
| Purpose | Resolve the authoritative definition of the measure represented by this report |

## Authoritative specification

[Canonical Metric record: `dea:metric-3-d-secure-pass-rate`](https://github.com/technehub-labs/dea-catalog-metrics/blob/main/entities/v1-alpha/0-9/dea:metric-3-d-secure-pass-rate/dea:metric-3-d-secure-pass-rate.yaml)

The upstream Metric record is authoritative for the metric's formula, inputs, unit semantics, directionality, classifications, measurement nature and quality metadata. Consult that record directly. This page intentionally does not reproduce those fields, avoiding a second copy that could drift from the source.

## Source identity and metadata

| Metadata | Value |
|---|---|
| Source repository | `technehub-labs/dea-catalog-metrics` |
| Source path | `entities/v1-alpha/0-9/dea:metric-3-d-secure-pass-rate/dea:metric-3-d-secure-pass-rate.yaml` |
| Source canonical ID | `dea:metric-3-d-secure-pass-rate` |
| Source version | `1.1.0` |
| Source lifecycle status | `admitted` |
| Source change reference | `CR-MET-025` |
| Verification state/date | Source YAML inspected on 2026-12-06 |
| Source author / maintainer | Not documented in the source record |
| Repository/content licence | Not assessed by this package component |

The source record's `source_credit` value is not treated here as a substitute for repository or content licensing terms.

## Source caveat

The upstream Metric README currently describes the record as a “Candidate Performance Metric”, while its canonical YAML states `lifecycle_status: admitted` and records admission under CR-MET-025. This component follows the canonical YAML and links directly to it. The upstream README discrepancy is recorded for source-owner review; it is not changed by this Information Asset catalogue pilot.

## Maintenance rule

Re-check the upstream canonical record when using this specification reference. If its canonical ID, version, lifecycle status or path changes, update this navigation page through a reviewed change. Do not copy or independently maintain the metric formula, unit, classifications or quality assertions here.
