# CR-38 Pilot Consolidation and Package Convention Decisions

**Assessment date:** 2026-12-06  
**Baseline:** CR-IA-CAT-14 package contract; inventory report and metric specification-reference pilot  
**Purpose:** Convert the four-family pilot evidence into stable package conventions before validator engineering.

## 1. Decision summary

The inventory and source inspections support a conditional, evidence-led package model. They do not support a uniform enrichment operation across all 4,198 packages.

| Decision | Outcome | Rationale |
|---|---|---|
| Preserve mandatory package baseline | Confirmed | All 4,198 packages have canonical YAML, root README, evidence README and references README in the inventory census |
| Preserve 12-section entity README | Confirmed | Supporting navigation belongs within existing sections; no heading change |
| Create all optional directories | Rejected | Zero optional directories in the baseline census is not a defect; optionality is intentional |
| Add a metric specification pointer | Accepted as pilot | Separate canonical Metric catalogue owns the measure definition; local pointer improves resolution without duplication |
| Add a package manifest | Not justified | Canonical YAML, CATALOG.yaml, DISCOVERY.yaml and deterministic directory inspection currently provide the necessary structure |
| Start validator implementation now | Deferred | Component conventions and valid/invalid/exception fixtures should be reviewed first |
| Begin broad migration | Not justified | One representative per family is not a prevalence assessment; migrate only after targeted source and consumer-value review |

## 2. Four-family evidence and disposition

The structural census covers 4,198 packages: 3,814 process, 140 capability, 200 metric and 44 ungrounded. It is a tree census, not semantic certification of all records.

| Family | Representative pattern | Source finding | Optional-component disposition |
|---|---|---|---|
| Process | Report derived from a process output | Source resolves to an L3 Activity with candidate lifecycle. It provides process context and a worked example, but not a report specification or consumer access instructions. | No specification or usage component justified on current evidence. Preserve the candidate source status; revisit only with a confirmed consumer contract or usage source. |
| Capability | Business Capability Documentation Standard | The referenced document is normative and is itself the Information Asset. | Do not create a duplicate local specification or usage guide. Link to the authoritative asset/source. |
| Metric | 3 D Secure Pass Rate report | The identifier resolves to the canonical Metric record (v1.1.0, admitted, CR-MET-025), which owns formula, inputs, unit, directionality, classifications and quality metadata. Its README has a stale candidate label. | Admit a `specification/README.md` source pointer to the canonical YAML. Record source status and discrepancy; do not copy the metric semantics or edit the upstream README here. |
| Ungrounded | Channel design output and asserted consumer | Producer output is identified, but the inspected consuming process inputs do not corroborate consumption. Both process sources are candidate lifecycle. | No usage guide or diagram should present the consumption as confirmed. Route the relationship/evidence question separately; no optional component justified yet. |

The metric pilot is a worked pattern for source navigation, not a rule that every metric package must have a specification directory. The process, capability and ungrounded dispositions are equally important: no optional component is a valid result.

## 3. Artefact authority classes

Use one primary authority class for each supporting artefact:

1. **Canonical source** — owns the relevant entity facts or technical/policy contract.
2. **Approved supporting artefact** — governed and approved by its accountable authority.
3. **Derived explanation** — package-authored explanation grounded in named sources and labelled non-canonical.
4. **Illustrative example** — explanatory example, labelled actual or synthetic and bounded by stated assumptions.
5. **Draft or assessment** — proposal, analysis or unresolved work that is not presented as approved fact.

Authority class and verification state are separate. A source pointer can be verified as resolvable without certifying the source's semantic correctness or rights.

## 4. Metadata applicability decisions

Metadata must be component-specific. Do not create a universal mandatory metadata schema that forces irrelevant fields or guesses.

| Field | Source pointer | Authored specification / usage | Example | Diagram | Governance |
|---|---|---|---|---|---|
| Associated canonical Information Asset ID | Required | Required | Required | Required | Required |
| Component type and purpose | Required | Required | Required | Required | Required |
| Authority class and status | Required | Required | Required | Required | Required |
| Source repository/system and exact path/URI | Required | Conditional | Conditional | Required for sourced claims | Required for sourced claims |
| Source canonical ID | Required when one exists | Conditional | Conditional | Conditional | Conditional |
| Version/release/date | Conditional when source exposes it | Conditional | Conditional | Conditional | Conditional |
| Verification/review state and date | Required | Required | Required | Required | Required |
| Author/owner/steward | Conditional; unknown if not documented | Required when known | Conditional | Conditional | Required when known |
| Rights/licence/redistribution | Conditional; otherwise not assessed | Conditional | Required before redistribution | Conditional | Conditional |
| Related canonical IDs/predicates | Only when asserted | Only when asserted | Only when asserted | Every asserted edge grounded | Only when asserted |
| Limitations/unresolved matters | Required when material | Required when material | Required when material | Required when material | Required when material |

The metric pointer demonstrates the distinction: its source path, canonical ID, version, lifecycle and verification date are recorded; maintainer and licence are explicitly unknown/not assessed. Its `source_credit` string is not treated as a licence.

## 5. Package navigation decisions

- The entity root README remains the package entry point and retains its exact 12-section CR-IA-CAT-14 heading contract.
- The root README links to optional components from the most relevant existing section.
- `evidence/README.md` remains the evidence index.
- `references/README.md` remains the relationship and external-reference index.
- Canonical relationship instances remain only in entity YAML.
- Relative links are used for package-local artefacts; external references target exact source paths where available.
- Do not duplicate full source inventories across the root README, evidence index and references index.

## 6. Validator requirements for the next phase

### Deterministic structural checks

- mandatory baseline file presence;
- package folder, YAML and README identity alignment;
- unchanged 12-section README headings and exact canonical description blockquote;
- local Markdown link resolution;
- approved optional-directory vocabulary;
- discoverability of each optional component from the root README or relevant index;
- required component identity, type, purpose, authority class and status;
- source identity/path and applicable metadata for source pointers;
- explicit unknown states rather than fabricated values;
- no mandatory package manifest or empty directories.

### Human semantic assurance

Steward/domain review must assess source authority and relevance, evidence sufficiency, currentness, interpretation, examples, diagrams, business meaning, policy approval and rights/redistribution where judgement is required.

Structural conformance must never be reported as semantic certification.

## 7. Exceptions and migration

A validator exception must identify the package, rule, reason, evidence, owner/reviewer and review date or expiry condition. Exceptions must be narrow and must not suppress unrelated checks.

No repository-wide migration is authorised by this pilot. Any future tranche must be based on a targeted package/source review and report:

- packages examined and selection method;
- components admitted and rejected, with reasons;
- structural conformance and exceptions;
- semantic review findings;
- source access/rights limitations;
- unresolved canonical evidence or relationship corrections routed to separate CRs.

## 8. Explicitly separate follow-up work

The metric package's bare-ID `evidence.sources.reference` is a canonical evidence-reference issue and remains outside CR-38. The upstream Metric README lifecycle-label discrepancy belongs to the Metric catalogue. The ungrounded sample's producer/consumer corroboration question is a separate evidence/relationship matter. None is silently repaired by this package-convention work.

## 9. Recommendation

Accept the package standard and component template as the basis for the next review gate. After review, implement deterministic validator checks and fixtures in a separate PR. Only after those checks are tested should a measured migration tranche be proposed.
