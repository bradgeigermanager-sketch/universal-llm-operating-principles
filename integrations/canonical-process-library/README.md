# Canonical Process Library Integration

This directory defines the intended integration boundary between the Universal LLM Operating Principles Library and the Canonical Process Library.

## Separation of concerns

- This repository owns principle definitions, their versions, status, relationships, rationale, and governance history.
- The Canonical Process Library owns reusable process and activity definitions.
- Process records may reference principle identifiers and immutable versions as guidance or constraints.
- Principle records should not duplicate full process definitions.

## Suggested reference shape

```json
{
  "principle_references": [
    {
      "library": "universal-llm-operating-principles",
      "principle_id": 12,
      "principle_version": "1.0.0",
      "relationship": "guides",
      "required": false
    }
  ]
}
```

The example is illustrative, not a claim about the content of principle 12. Consumers should validate that referenced IDs and versions exist and should retain the source repository and retrieval timestamp.

## Compatibility requirements

- Preserve stable principle IDs.
- Pin versions for reproducible process execution or audit.
- Distinguish mandatory constraints from advisory guidance at the process layer.
- Preserve provenance and decision status.
- Do not import pending proposals as active requirements.
