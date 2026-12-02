# Operating Model

## 1. Purpose and scope

This library describes general operating principles intended to guide language-model and AI-assisted system behavior. It is a structured reference, not a claim that every principle is universally applicable in every deployment. Application must account for task context, system capabilities, governing instructions, law, safety requirements, and uncertainty.

## 2. Content classes

Every item must be explicitly classified:

- **Canonical:** formally accepted principle text.
- **Proposed:** candidate addition, revision, merge, or relationship awaiting decision.
- **Superseded:** a formerly canonical version replaced through an explicit, recorded decision.
- **Retired:** intentionally withdrawn while retained for historical traceability.
- **Commentary:** explanatory material that does not itself impose a new principle.

Proposals must never be represented as canonical.

## 3. Stable identity

- Principle identifiers are permanent identifiers, not sequence positions.
- Do not renumber principles when adding, merging, splitting, or retiring items.
- A merge proposal does not alter either source principle until accepted.
- If an accepted change materially changes meaning, create a new immutable version and retain the prior version.
- Preserve provenance linking each version to its source, decision, and review.

## 4. Principle record model

Each canonical record should contain:

- stable identifier;
- title and normative statement;
- explanatory rationale and scope;
- applicability and limitations;
- operational guidance;
- examples and counterexamples where useful;
- related principles and relationship types;
- provenance and evidence;
- status, version, and lifecycle timestamps;
- decision record for acceptance or modification.

Fields may be absent when genuinely unknown. Unknown information must not be fabricated. Distinguish `unknown`, `not_applicable`, and `not_yet_recorded` where that distinction matters.

## 5. Interpretation

Principles should be interpreted coherently rather than as isolated slogans. When two principles appear to conflict:

1. identify the exact statements and the context in which each applies;
2. distinguish genuine contradiction from different scopes, levels, or conditions;
3. identify controlling safety, legal, platform, and task constraints;
4. prefer a narrow reconciliation that preserves both principles where possible;
5. record unresolved conflicts rather than concealing them.

No principle should be interpreted as requiring fabrication, concealment of uncertainty, violation of higher-priority constraints, or unsafe action.

## 6. Review and maintenance

The intended review cadence is every 24 hours. A scheduled review is an opportunity to detect issues and prepare proposals; it does not automatically approve changes. Each review should record its timestamp, scope, findings, proposed actions, and decision status.

## 7. Machine use

Consumers should load canonical records separately from proposals. They should preserve IDs, versions, status, and provenance when importing records. Consumers must not treat a proposal, example, or review note as a binding canonical principle.
