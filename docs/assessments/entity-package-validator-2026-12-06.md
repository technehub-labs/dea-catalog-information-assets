# CR-38 Entity Package Validator Implementation

**Date:** 2026-12-06  
**Implementation:** scripts/check_entity_packages.py  
**Regression tests:** tests/test_entity_package_validator.py  
**Gate:** Added after the existing CR-14 Gate 6 documentation validator.

## 1. Purpose

Implement the deterministic subset of the CR-38 package standard without changing canonical entity records or weakening existing validation. The new gate complements, rather than replaces, scripts/check_record_documentation.py.

## 2. Implemented checks

- Mandatory CR-14 package files: entity README, evidence README and references README.
- Approved package-level directory vocabulary: evidence, references, specification, usage, examples, diagrams and governance.
- Required component README for every instantiated optional component.
- Component identity, type, purpose, authority class and status metadata.
- Authority class constrained to the five classes defined by the package standard.
- Source repository, source path and verification metadata rows for specification pointers.
- Discoverability of each optional component from the root README or evidence/references index.
- Relative Markdown link resolution across package Markdown documents, including repository-boundary protection.
- Package discovery from canonical YAML file/directory identity.

The existing Gate 6 continues to enforce the exact twelve-section entity README contract, canonical description blockquote, identity, evidence, classification deferral and relationship preservation.

## 3. Regression coverage

The unit tests cover:
1. a valid specification-reference package;
2. rejection of an unapproved package directory;
3. rejection of a broken local Markdown link;
4. rejection of an unsupported authority class;
5. rejection of an optional component that is not discoverable.

## 4. Deliberate limitations

The validator does not certify:
- source authority, relevance or semantic correctness;
- evidence sufficiency or source currentness;
- business interpretation, usage suitability or diagram correctness;
- policy/control approval;
- rights, licence or redistribution permissions;
- whether an unknown value is factually correct.

It checks the presence and vocabulary of structural metadata, not the truth of the claims. Human steward/domain review remains mandatory where the standard requires it.

No canonical YAML, relationship, classification, lifecycle, generated catalogue/discovery projection or metamodel changes are included. No mass migration or empty optional directories are introduced.

## 5. Local execution

\`\`\`bash
python3 scripts/check_record_documentation.py
python3 scripts/check_entity_packages.py
python3 -m unittest discover -s tests -p 'test_entity_package_validator.py'
\`\`\`

A successful result means structural conformance only, not semantic certification.
