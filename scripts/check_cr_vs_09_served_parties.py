#!/usr/bin/env python3
"""CR-VS-09 served-party acceptance test.

The issue #9 consumer population is deliberately bounded to ten generic
ValueStreams. This gate asserts the exact mapping, rejects unapproved
customer_ref additions elsewhere, and keeps stage actor assignment separate.
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
ENT = ROOT / "entities" / "v1-alpha"
SNAPSHOT = ROOT / "tools" / "id-sets" / "actors-ids.txt"

EXPECTED = {
    "Order to Cash": "actors:actor-customer-dsay5c",
    "Issue to Resolve": "actors:actor-customer-dsay5c",
    "Contract to Renewal": "actors:actor-customer-dsay5c",
    "Return to Credit": "actors:actor-customer-dsay5c",
    "Procure to Pay": "actors:actor-supplier-w3p9p8",
    "Hire to Retire": "actors:actor-employee-mxc2nv",
    "Acquire to Retire": "actors:actor-internal-asset-custodian-z7xx8v",
    "Concept to Launch": "actors:actor-market-segment-qzpgu2",
    "Plan to Forecast": "actors:actor-governance-stakeholder-yxf6cd",
    "Record to Report": "actors:actor-governance-stakeholder-yxf6cd",
}

EXPECTED_SNAPSHOT = {
    "actors:actor-architect-example-rwpe9z",
    "actors:actor-architecture-ci-pipeline-cz8zmp",
    "actors:actor-conformance-review-agent-svhhwu",
    "actors:actor-customer-dsay5c",
    "actors:actor-employee-mxc2nv",
    "actors:actor-governance-stakeholder-yxf6cd",
    "actors:actor-internal-asset-custodian-z7xx8v",
    "actors:actor-market-segment-qzpgu2",
    "actors:actor-supplier-w3p9p8",
}


def main() -> int:
    failures = []
    found = {}
    for path in sorted(ENT.glob("value-stream-*/value-streams-*.yaml")):
        record = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        name = record.get("name")
        customer_ref = record.get("customer_ref")
        if name in EXPECTED:
            found[name] = path
            actual = customer_ref
            expected = EXPECTED[name]
            if actual != expected:
                failures.append(f"{name}: expected customer_ref {expected!r}, got {actual!r}")
            if record.get("actor_refs") not in (None, []):
                failures.append(f"{name}: stream-level actor_refs must remain unpopulated")
            for i, stage in enumerate(record.get("value_stages") or []):
                if stage.get("actor_refs") not in (None, []):
                    failures.append(f"{name}: value_stages/{i}/actor_refs must remain unpopulated")
        elif customer_ref:
            failures.append(f"{name}: unexpected customer_ref outside the approved ten-stream set: {customer_ref}")

    for name in EXPECTED:
        if name not in found:
            failures.append(f"missing expected ValueStream record: {name}")

    if not SNAPSHOT.is_file():
        failures.append("vendored Actors id snapshot is missing")
    else:
        snapshot_ids = {
            line.strip() for line in SNAPSHOT.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        }
        if snapshot_ids != EXPECTED_SNAPSHOT:
            failures.append(
                f"Actors snapshot mismatch: expected {len(EXPECTED_SNAPSHOT)} canonical ids, "
                f"found {len(snapshot_ids)}; missing={sorted(EXPECTED_SNAPSHOT - snapshot_ids)}, "
                f"unexpected={sorted(snapshot_ids - EXPECTED_SNAPSHOT)}"
            )

    if failures:
        for failure in failures:
            print(f"  ✗ {failure}")
        print(f"CR-VS-09 served-party acceptance: FAILED ({len(failures)} finding(s))")
        return 1

    print("CR-VS-09 served-party acceptance: passed (10 exact mappings; 9 canonical Actor IDs; stage actor refs deferred)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
