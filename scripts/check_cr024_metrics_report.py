#!/usr/bin/env python3
"""Assert the Value Streams CR-024 Performance Metrics acceptance contract."""
from __future__ import annotations
import json
import sys
from pathlib import Path

EXPECTED = {
    "dea:metric-perfect-order-rate",
    "dea:metric-days-sales-outstanding",
    "dea:metric-first-time-match-rate",
    "dea:metric-invoice-processing-cycle-time",
    "dea:metric-first-contact-resolution",
    "dea:metric-on-time-delivery-rate",
    "dea:metric-time-to-hire",
    "dea:metric-voluntary-turnover-rate",
    "dea:metric-cash-forecast-accuracy",
    "dea:metric-financial-close-cycle-time",
    "dea:metric-financial-restatement-count",
    "dea:metric-net-revenue-retention",
    "dea:metric-return-rate",
    "dea:metric-asset-utilization-rate",
}
PIN = "998808e4f2e614a28c907c88c383abc40e226476"
VERSION = "snapshot-2026-12-23"
CATALOG = "urn:opendea:catalog:metrics"

def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts/cr024-metrics.json")
    report = json.loads(path.read_text(encoding="utf-8"))
    summary = report.get("summary", {})
    refs = report.get("references", [])
    findings = report.get("findings", [])
    actual = [r.get("target_entity") for r in refs]
    errors = []
    if summary.get("references") != len(EXPECTED) or len(refs) != len(EXPECTED):
        errors.append(f"expected {len(EXPECTED)} references, got {len(refs)}")
    if len(actual) != len(set(actual)):
        errors.append("duplicate target entity references found")
    if set(actual) != EXPECTED:
        errors.append(f"target set mismatch: missing={sorted(EXPECTED-set(actual))}; unexpected={sorted(set(actual)-EXPECTED)}")
    if summary.get("errors") != 0 or findings:
        errors.append(f"validator findings present: summary={summary}, findings={findings}")
    for ref in refs:
        if ref.get("target_catalog") != CATALOG:
            errors.append(f"unexpected target catalog for {ref.get('target_entity')}")
        if ref.get("pinned_version") != VERSION or ref.get("pinned_revision") != PIN:
            errors.append(f"wrong immutable pin for {ref.get('target_entity')}")
        if ref.get("pinned_authoritative_state") != "admitted":
            errors.append(f"target is not admitted: {ref.get('target_entity')}")
        if ref.get("current_revision") != PIN or ref.get("current_version") != VERSION:
            errors.append(f"current comparison pin drift for {ref.get('target_entity')}")
        if ref.get("revalidation_required"):
            errors.append(f"unexpected revalidation requirement for {ref.get('target_entity')}")
    if errors:
        print("CR-024 metrics qualification: FAILED")
        for error in errors:
            print(f" - {error}")
        return 1
    print(f"CR-024 metrics qualification: PASSED ({len(refs)} exact references; zero findings; pin {PIN})")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
