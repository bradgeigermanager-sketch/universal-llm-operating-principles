# Governance and Revision Policy

## Decision states

Use explicit states: `draft`, `proposed`, `accepted`, `rejected`, `deferred`, `superseded`, and `retired`.

Only an explicit acceptance decision moves a proposal into the canonical collection. Silence, elapsed time, automated validation, or inclusion in a review report is not acceptance.

## Change classes

1. **Addition:** proposes a new stable identifier.
2. **Clarification:** explains an existing principle without changing its normative meaning.
3. **Revision:** changes wording, scope, or normative meaning.
4. **Merge:** proposes consolidating two or more principles.
5. **Split:** proposes dividing one principle into distinct principles.
6. **Relationship:** records a dependency, overlap, tension, or other link without changing either principle.
7. **Retirement:** proposes ending active use while preserving history.

## Required proposal information

A proposal should include its identifier, change class, status, affected principles, current text (when available), proposed text, rationale, impact analysis, alternatives considered, evidence/provenance, compatibility concerns, and decision record.

## Immutable history

Do not overwrite historical decisions or erase prior principle versions. Record accepted changes as new versions or additive events. Corrections to clerical errors should also be traceable.

## Approval safeguards

- Automated checks may identify structural defects but cannot approve substantive changes.
- Similarity scores and automated critiques are advisory, not decisions.
- A proposed merge requires explicit review of whether the principles are genuinely redundant and whether any distinct scope or safeguard would be lost.
- Conflicts must be documented and resolved transparently.
- Preserve dissenting rationale when it materially informs interpretation.
- Never infer approval from an ambiguous conversational statement.

## Review cadence

The target cadence is one review every 24 hours. A review can conclude with no change. Record the review even when it produces no accepted modifications. Emergency review may occur at any time.

## Current baseline decision

The latest retrieved review record states that principles 1–100 remain established and no changes were approved as of 2026-12-01. Proposed additions, integrations, and refinements are listed in `../data/change-register.json`; their status remains pending.
