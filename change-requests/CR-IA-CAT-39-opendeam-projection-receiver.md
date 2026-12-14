# CR-IA-CAT-39: OpenDEAM Allocation Projection Receiver

| Field | Value |
|---|---|
| **CR** | CR-IA-CAT-39 |
| **Title** | Install validated OpenDEAM allocation projection receiver |
| **Status** | Proposed (this PR) |
| **Layer** | Catalogue governance and automation |
| **Repository** | `technehub-labs/dea-catalog-information-assets` |
| **Date** | 2026-12-14 |
| **Depends on** | OpenDEAM v0.9.3; canonical projector in `dea-architecture-framework`; fan-out contract tracked by `dea-architecture-framework#38` |
| **Canonical data changes** | None proposed |

## 1. Purpose

Install the repository-generic receiver for root-model allocation projection so the Information Asset catalogue can receive validated, versioned allocation events from OpenDEAM. The root model remains the sole authority for allocation and lifecycle; this catalogue remains the authority for its identity, descriptive content, records, status and generated inventory.

## 2. Receiver contract

The receiver accepts only the `opendeam-allocation-projection` repository-dispatch event and validates:

- target repository identity, including owner;
- root-model version and matching version tag;
- exact checked-out root-model commit SHA;
- entity IDs against the complete Information Asset allocation registered in that root-model revision;
- deterministic SHA-256 event identity.

It checks out the exact root-model commit and invokes the canonical `scripts/project_catalogue_allocation.py` projector from that checkout. It does not fork or duplicate projection logic.

## 3. Change scope and preservation

The automation may open a pull request changing only `metamodel-pointer.yaml`. The projector updates the allocation-bearing `metamodel:` block while preserving the catalogue-owned top-level identity, `links`, `metamodel_version`, and other non-allocation metadata.

The receiver must not modify:

- `CATALOG.yaml` or `DISCOVERY.yaml`;
- Information Asset records, evidence, relationships or lifecycle;
- catalogue identity, description, owner or catalogue status;
- the OpenDEA metamodel release pin (`metamodel_version: 1.0.0`);
- the allocation validator's independent reusable-workflow implementation pin.

## 4. Validation and rollout

A dedicated projection-contract workflow runs unit tests for valid, stale, misdirected, incomplete, foreign and tampered events. After this receiver is merged, replay the registered OpenDEAM v0.9.3 event. Review and merge the generated pointer-only projection separately; then align the consumer validator and local consistency gate to v0.9.3 in a separate change.

No release fan-out is considered complete until the receiver outcome and resulting catalogue projection are verified.
