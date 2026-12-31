# Universal LLM Operating Principles

A versioned, reviewable library of operating principles for language models and AI-assisted systems.

**Repository status:** foundational structure initialized; canonical principle text is awaiting source import.  
**Governance baseline:** the original principles 1–100 remain the established baseline. No substantive changes to that baseline are approved as of the latest recorded review (2026-12-01).

## Goals

- Preserve stable principle identifiers and the intent of each canonical principle.
- Distinguish canonical content from proposed additions, revisions, merges, and commentary.
- Make principles machine-readable, schema-validated, traceable, and suitable for reuse by other systems.
- Record relationships and dependencies without silently collapsing distinct principles.
- Support periodic review and transparent, additive version history.

## Repository map

- `specification/` — operating model, data contract, and governance.
- `data/` — machine-readable library manifest and change register.
- `schemas/` — JSON Schema contracts.
- `principles/` — human-readable canonical and proposed principle records.
- `reviews/` — review protocol and review history.
- `validation/` — validation rules and local validator.
- `.github/workflows/` — automated validation on pushes and pull requests.
- `integrations/` — integration guidance for the Canonical Process Library.

## Canonical content import

The exact source text of principles 1–100 is not included in this initial repository bootstrap. It must be imported from the originating collection before individual principle records are published. **No principle text has been invented or reconstructed here.** Until that import is complete, the data manifest deliberately records the canonical set as pending source transcription.

## Current governance snapshot

- Canonical baseline: principles 1–100.
- Approved changes to canonical baseline: none recorded.
- Pending proposed additions: 102–105 and 107–110.
- Proposed integrations: 101 → 47; 106 → 82; 111 → 67; 112 → 64.
- Proposed refinements to existing principles: 1, 8, 20, 36, 37, 42, 47, 64, 67, 82, and 84.
- All proposals above remain unaccepted unless a later, explicit decision is recorded.
- Identifier gaps are intentional. Never renumber existing principles to close gaps.

See [the governance register](data/change-register.json) and [the revision policy](specification/GOVERNANCE_AND_REVISION_POLICY.md).

## Contributing

Submit proposed changes as clearly labeled proposals. Include rationale, affected identifiers, evidence or examples, compatibility implications, and a validation plan. Do not edit canonical text merely to make a proposal appear accepted.

## License

No license has been selected in this bootstrap. Add a license only after the repository owner chooses one.


## Repository inventory

See [INVENTORY.md](INVENTORY.md) for the repository inventory status and validation checklist. This inventory is explicitly incomplete until its exact source commit and full recursive tree have been verified.
