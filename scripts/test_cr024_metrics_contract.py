#!/usr/bin/env python3
"""Positive and negative CR-024 reference-contract tests (requires prepared snapshots)."""
from __future__ import annotations
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/entity.schema.json").read_text(encoding="utf-8"))
PINS = ROOT / ".cr024/consumer-pins.yaml"
PORTFOLIO = ROOT / "governance/registers/catalog-portfolio.yaml"
VALIDATOR = ROOT / "governance/registers/check_cross_catalog_refs.py"
SNAPSHOT = ROOT / ".cr024/snapshots/metrics-pinned/CATALOG.yaml"
CATALOG = "urn:opendea:catalog:metrics"
VERSION = "snapshot-2026-12-23"
VALID_ID = "dea:metric-perfect-order-rate"
MISSING_ID = "dea:metric-cr024-missing-target"

def block(entity_id: str, lifecycle: str = "admitted") -> dict:
    return {
        "catalog": CATALOG,
        "pinned_version": VERSION,
        "entity_id": entity_id,
        "lifecycle_status": lifecycle,
        "role": "information",
    }

def main() -> int:
    validator = jsonschema.Draft7Validator(SCHEMA)
    valid_record = yaml.safe_load((ROOT / "schemas/fixtures/example-valid.yaml").read_text(encoding="utf-8"))
    valid_record["metrics"] = [{"name": "Fixture metric", "definition": "Fixture",
                                "catalog_ref": block(VALID_ID)}]
    assert not list(validator.iter_errors(valid_record)), "valid five-key catalog_ref rejected"

    malformed = copy.deepcopy(valid_record)
    malformed["metrics"] = [{"name": "Fixture metric", "definition": "Fixture",
                             "catalog_ref": {"catalog": CATALOG, "entity_id": VALID_ID}}]
    assert list(validator.iter_errors(malformed)), "malformed catalog_ref unexpectedly accepted"

    candidate_schema = copy.deepcopy(valid_record)
    candidate_schema["metrics"] = [{"name": "Fixture metric", "definition": "Fixture",
                                    "catalog_ref": block(VALID_ID, "candidate")}]
    assert list(validator.iter_errors(candidate_schema)), "candidate lifecycle unexpectedly accepted by schema"

    snapshot = yaml.safe_load(SNAPSHOT.read_text(encoding="utf-8")) or {}
    entities = snapshot.get("catalog", {}).get("entities", [])
    candidates = [e.get("id") for e in entities if e.get("lifecycle_status") == "candidate" and e.get("id")]

    # One central-validator invocation exercises a valid target alongside
    # unresolved and, where available, candidate targets.
    metrics = [
        {"name": "Valid fixture metric", "definition": "Fixture", "catalog_ref": block(VALID_ID)},
        {"name": "Missing fixture metric", "definition": "Fixture", "catalog_ref": block(MISSING_ID)},
    ]
    if candidates:
        metrics.append({"name": "Candidate fixture metric", "definition": "Fixture",
                        "catalog_ref": block(candidates[0], "candidate")})
    record = {
        "id": "value-streams:value-stream-fixture-example-fxtrx2",
        "metrics": metrics,
    }

    with tempfile.TemporaryDirectory(prefix="cr024-consumer-") as tmp:
        root = Path(tmp)
        (root / "consumer.yaml").write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
        report_path = root / "report.json"
        result = subprocess.run(
            [sys.executable, str(VALIDATOR), "--portfolio", str(PORTFOLIO),
             "--pins", str(PINS), "--consumer-root", str(root), "--report", str(report_path)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        report = json.loads(report_path.read_text(encoding="utf-8")) if report_path.exists() else {}

    findings = report.get("findings", [])
    finding_targets = {f.get("target_entity") for f in findings}
    resolved_targets = {r.get("target_entity") for r in report.get("references", [])}
    assert result.returncode != 0, "negative references unexpectedly passed the central validator"
    assert MISSING_ID in finding_targets, f"unresolved target not rejected: {report}"
    assert VALID_ID in resolved_targets, f"valid target did not resolve alongside negative cases: {report}"
    if candidates:
        assert candidates[0] in finding_targets, f"candidate target not rejected: {report}"
        print(f"candidate-target rejection: passed ({candidates[0]})")
    else:
        print("candidate-target central rejection: no candidate in pinned snapshot; schema rejection passed")

    print("CR-024 contract tests: passed (valid, malformed, candidate, unresolved target)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
