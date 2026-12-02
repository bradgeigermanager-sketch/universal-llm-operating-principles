#!/usr/bin/env python3
"""Structural validation for the Universal LLM Operating Principles data files."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "principles.json"
REGISTER = ROOT / "data" / "change-register.json"

def load(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)

def main():
    library = load(DATA)
    register = load(REGISTER)
    errors = []
    principles = library.get("principles", [])
    ids = [item.get("id") for item in principles]
    if len(ids) != len(set(ids)):
        errors.append("Duplicate principle identifiers found.")
    for item in principles:
        if not isinstance(item.get("id"), int) or item["id"] < 1:
            errors.append(f"Invalid principle id: {item.get('id')!r}")
        for field in ("status", "version", "title", "statement"):
            if not item.get(field):
                errors.append(f"Principle {item.get('id')}: missing required field {field!r}.")
        if item.get("status") == "accepted" and item.get("decision", {}).get("state") != "accepted":
            errors.append(f"Principle {item.get('id')}: accepted status lacks accepted decision state.")
        for relation in item.get("relationships", []):
            if relation.get("target_id") == item.get("id"):
                errors.append(f"Principle {item.get('id')}: self-referential relationship.")
    known = set(ids)
    for item in principles:
        for relation in item.get("relationships", []):
            target = relation.get("target_id")
            if target not in known:
                errors.append(f"Principle {item.get('id')}: relationship target {target} is not present.")
    proposal_ids = [p.get("id") for p in register.get("proposals", [])]
    if len(proposal_ids) != len(set(proposal_ids)):
        errors.append("Duplicate change-register proposal identifiers found.")
    if library.get("integrity", {}).get("proposals_are_canonical") is not False:
        errors.append("Library must explicitly state that proposals are not canonical.")
    if errors:
        for error in errors:
            print("ERROR:", error)
        raise SystemExit(1)
    print(f"Validation passed: {len(principles)} principle records; {len(proposal_ids)} tracked proposals.")
    if library.get("canonical_baseline", {}).get("source_text_status") != "complete":
        print("NOTICE: Canonical source text import is incomplete; no individual principles are being represented yet.")

if __name__ == "__main__":
    main()
