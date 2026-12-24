#!/usr/bin/env python3
"""Negative and positive CR-024 reference-contract tests (requires prepared snapshots)."""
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

def block(entity_id: str, lifecycle: str = "admitted") -> dict:
    return {
        "catalog": CATALOG,
        "pinned_version": VERSION,
        "entity_id": entity_id,
        "lifecycle_status": lifecycle,
        "role": "information",
    }

def run_validator(entity_id: str, lifecycle: str = "admitted") -> tuple[int, dict]:
    with tempfile.TemporaryDirectory(prefix="cr024-consumer-") as tmp:
        root = Path(tmp)
        record = {
            "id": "value-streams:value-stream-fixture-example-fxtrx2",
            "metrics": [{"name": "Fixture metric", "definition": "Fixture", "catalog_ref": block(entity_id, lifecycle)}],
        }
        (root / "consumer.yaml").write_text(yaml.safe_dump(record, sort_keys=False), encoding="utf-8")
        report_path = root / "report.json"
        result = subprocess.run(
            [sys.executable, str(VALIDATOR), "--portfolio", str(PORTFOLIO),
             "--pins", str(PINS), "--consumer-root", str(root), "--report", str(report_path)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        report = json.loads(report_path.read_text(encoding="utf-8")) if report_path.exists() else {}
        return result.returncode, report

def main() -> int:
    validator = jsonschema.Draft7Validator(SCHEMA)
    valid_record = yaml.safe_load((ROOT / "schemas/fixtures/example-valid.yaml").read_text(encoding="utf-8"))
    valid_record["metrics"] = [{"name": "Fixture metric", "definition": "Fixture",
                                "catalog_ref": block("dea:metric-perfect-order-rate")}]
    assert not list(validator.iter_errors(valid_record)), "valid five-key catalog_ref rejected"

    malformed = copy.deepcopy(valid_record)
    malformed["metrics"] = [{"name": "Fixture metric", "definition": "Fixture",
                             "catalog_ref": {"catalog": CATALOG, "entity_id": "dea:metric-perfect-order-rate"}}]
    assert list(validator.iter_errors(malformed)), "malformed catalog_ref unexpectedly accepted"

    candidate_schema = copy.deepcopy(valid_record)
    candidate_schema["metrics"] = [{"name": "Fixture metric", "definition": "Fixture",
                                    "catalog_ref": block("dea:metric-perfect-order-rate", "candidate")}]
    assert list(validator.iter_errors(candidate_schema)), "candidate lifecycle unexpectedly accepted by schema"

    code, report = run_validator("dea:metric-perfect-order-rate")
    assert code == 0 and report.get("summary", {}).get("references") == 1 and not report.get("findings"), (
        f"valid reference failed central validator: rc={code}, report={report}"
    )

    code, report = run_validator("dea:metric-cr024-missing-target")
    assert code != 0 and report.get("findings"), "unresolved target was not rejected by central validator"

    snapshot = yaml.safe_load(SNAPSHOT.read_text(encoding="utf-8")) or {}
    entities = snapshot.get("catalog", {}).get("entities", [])
    candidates = [e.get("id") for e in entities if e.get("lifecycle_status") == "candidate" and e.get("id")]
    if candidates:
        code, report = run_validator(candidates[0], "candidate")
        assert code != 0 and report.get("findings"), (
            f"candidate target was not rejected by central validator: {candidates[0]}"
        )
        print(f"candidate-target rejection: passed ({candidates[0]})")
    else:
        print("candidate-target central rejection: no candidate target in pinned snapshot; schema rejection passed")

    print("CR-024 contract tests: passed (valid, malformed, candidate, unresolved target)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
