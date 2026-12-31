"""Synthetic evidence gate. No deployment authority."""
import json
import sys
from pathlib import Path

REQUIRED = ("integrity", "pinned_versions", "sbom", "license_review",
            "fresh_advisories", "scan_complete", "risk_review", "rollback")

def evaluate(evidence):
    if not isinstance(evidence, dict):
        return "0"
    if any(evidence.get(k) == "-" for k in REQUIRED):
        return "-"
    if all(evidence.get(k) == "+" for k in REQUIRED):
        return "+"
    return "0"

if __name__ == "__main__":
    try:
        state = evaluate(json.loads(Path(sys.argv[1]).read_text()))
    except (OSError, ValueError, IndexError):
        state = "0"
    print(json.dumps({"state": state, "deployment_authorized": False}))
    sys.exit({"+": 0, "0": 2, "-": 3}[state])
