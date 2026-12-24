#!/usr/bin/env python3
"""Assert the complete Value Streams CR-024 Performance Metrics acceptance contract."""
from __future__ import annotations
import json
import sys
from pathlib import Path

EXPECTED = {
    ("entities/v1-alpha/value-stream-order-to-cash-sc8gbu/value-streams-value-stream-order-to-cash-sc8gbu.yaml", "dea:metric-perfect-order-rate"),
    ("entities/v1-alpha/value-stream-order-to-cash-sc8gbu/value-streams-value-stream-order-to-cash-sc8gbu.yaml", "dea:metric-days-sales-outstanding"),
    ("entities/v1-alpha/value-stream-procure-to-pay-utma5c/value-streams-value-stream-procure-to-pay-utma5c.yaml", "dea:metric-invoice-processing-cycle-time"),
    ("entities/v1-alpha/value-stream-procure-to-pay-utma5c/value-streams-value-stream-procure-to-pay-utma5c.yaml", "dea:metric-first-time-match-rate"),
    ("entities/v1-alpha/value-stream-issue-to-resolve-crmbay/value-streams-value-stream-issue-to-resolve-crmbay.yaml", "dea:metric-first-contact-resolution"),
    ("entities/v1-alpha/value-stream-plan-to-deliver-smmwpx/value-streams-value-stream-plan-to-deliver-smmwpx.yaml", "dea:metric-on-time-delivery-rate"),
    ("entities/v1-alpha/value-stream-hire-to-retire-n6szcc/value-streams-value-stream-hire-to-retire-n6szcc.yaml", "dea:metric-time-to-hire"),
    ("entities/v1-alpha/value-stream-hire-to-retire-n6szcc/value-streams-value-stream-hire-to-retire-n6szcc.yaml", "dea:metric-voluntary-turnover-rate"),
    ("entities/v1-alpha/value-stream-plan-to-forecast-89vb4q/value-streams-value-stream-plan-to-forecast-89vb4q.yaml", "dea:metric-cash-forecast-accuracy"),
    ("entities/v1-alpha/value-stream-record-to-report-zw9z2r/value-streams-value-stream-record-to-report-zw9z2r.yaml", "dea:metric-financial-close-cycle-time"),
    ("entities/v1-alpha/value-stream-record-to-report-zw9z2r/value-streams-value-stream-record-to-report-zw9z2r.yaml", "dea:metric-financial-restatement-count"),
    ("entities/v1-alpha/value-stream-contract-to-renewal-5x3r4x/value-streams-value-stream-contract-to-renewal-5x3r4x.yaml", "dea:metric-net-revenue-retention"),
    ("entities/v1-alpha/value-stream-return-to-credit-qan2dn/value-streams-value-stream-return-to-credit-qan2dn.yaml", "dea:metric-return-rate"),
    ("entities/v1-alpha/value-stream-acquire-to-retire-g5x89g/value-streams-value-stream-acquire-to-retire-g5x89g.yaml", "dea:metric-asset-utilization-rate"),
    ("entities/v1-alpha/value-stream-customs-clearance-to-release-cfgc3b/value-streams-value-stream-customs-clearance-to-release-cfgc3b.yaml", "dea:metric-customs-clearance-cycle-time"),
    ("entities/v1-alpha/value-stream-ship-to-consignee-nrx42x/value-streams-value-stream-ship-to-consignee-nrx42x.yaml", "dea:metric-on-time-delivery-rate"),
    ("entities/v1-alpha/value-stream-commit-to-deploy-65cr4z/value-streams-value-stream-commit-to-deploy-65cr4z.yaml", "dea:metric-lead-time-for-changes"),
    ("entities/v1-alpha/value-stream-commit-to-deploy-65cr4z/value-streams-value-stream-commit-to-deploy-65cr4z.yaml", "dea:metric-release-frequency"),
    ("entities/v1-alpha/value-stream-guest-feedback-to-standard-hypdnq/value-streams-value-stream-guest-feedback-to-standard-hypdnq.yaml", "dea:metric-customer-satisfaction-score"),
    ("entities/v1-alpha/value-stream-loss-to-claim-settlement-bkjege/value-streams-value-stream-loss-to-claim-settlement-bkjege.yaml", "dea:metric-claims-leakage-rate"),
    ("entities/v1-alpha/value-stream-loss-to-claim-settlement-bkjege/value-streams-value-stream-loss-to-claim-settlement-bkjege.yaml", "dea:metric-claims-frequency-rate"),
    ("entities/v1-alpha/value-stream-churn-risk-to-save-pdce5j/value-streams-value-stream-churn-risk-to-save-pdce5j.yaml", "dea:metric-churn-rate-telecom"),
    ("entities/v1-alpha/value-stream-checkout-to-fulfillment-ngbewj/value-streams-value-stream-checkout-to-fulfillment-ngbewj.yaml", "dea:metric-on-time-delivery-rate"),
    ("entities/v1-alpha/value-stream-supplier-reconciliation-y49qc3/value-streams-value-stream-supplier-reconciliation-y49qc3.yaml", "dea:metric-first-time-match-rate"),
    ("entities/v1-alpha/value-stream-clinical-trial-recruitment-zqvzg9/value-streams-value-stream-clinical-trial-recruitment-zqvzg9.yaml", "dea:metric-clinical-trial-enrollment-cycle-time"),
    ("entities/v1-alpha/value-stream-onboard-to-activate-ft6jk9/value-streams-value-stream-onboard-to-activate-ft6jk9.yaml", "dea:metric-know-your-customer-onboarding-time"),
    ("entities/v1-alpha/value-stream-onboard-to-activate-ft6jk9/value-streams-value-stream-onboard-to-activate-ft6jk9.yaml", "dea:metric-onboarding-completion-rate"),
    ("entities/v1-alpha/value-stream-quote-to-bind-szgnjc/value-streams-value-stream-quote-to-bind-szgnjc.yaml", "dea:metric-policy-issuance-turnaround"),
    ("entities/v1-alpha/value-stream-developer-onboard-to-first-commit-zeszzp/value-streams-value-stream-developer-onboard-to-first-commit-zeszzp.yaml", "dea:metric-onboarding-time-to-value"),
    ("entities/v1-alpha/value-stream-usage-to-renewal-4hrrmg/value-streams-value-stream-usage-to-renewal-4hrrmg.yaml", "dea:metric-net-revenue-retention"),
    ("entities/v1-alpha/value-stream-incident-to-restore-7u3yyz/value-streams-value-stream-incident-to-restore-7u3yyz.yaml", "dea:metric-mean-time-to-restore-service"),
    ("entities/v1-alpha/value-stream-patient-access-to-admission-szj9jm/value-streams-value-stream-patient-access-to-admission-szj9jm.yaml", "dea:metric-door-to-provider-time"),
    ("entities/v1-alpha/value-stream-order-to-activation-uxqth5/value-streams-value-stream-order-to-activation-uxqth5.yaml", "dea:metric-provisioning-cycle-time-telecom"),
    ("entities/v1-alpha/value-stream-application-to-book-4yz2pa/value-streams-value-stream-application-to-book-4yz2pa.yaml", "dea:metric-loan-origination-cycle-time"),
    ("entities/v1-alpha/value-stream-application-to-book-4yz2pa/value-streams-value-stream-application-to-book-4yz2pa.yaml", "dea:metric-loan-application-approval-rate"),
    ("entities/v1-alpha/value-stream-trouble-to-restore-gtrgd8/value-streams-value-stream-trouble-to-restore-gtrgd8.yaml", "dea:metric-mean-time-to-restore-service"),
    ("entities/v1-alpha/value-stream-make-to-stock-release-xuv4fq/value-streams-value-stream-make-to-stock-release-xuv4fq.yaml", "dea:metric-first-pass-yield"),
    ("entities/v1-alpha/value-stream-admission-to-discharge-xeuu5u/value-streams-value-stream-admission-to-discharge-xeuu5u.yaml", "dea:metric-average-length-of-stay"),
    ("entities/v1-alpha/value-stream-admission-to-discharge-xeuu5u/value-streams-value-stream-admission-to-discharge-xeuu5u.yaml", "dea:metric-readmission-rate-within-30-days"),
    ("entities/v1-alpha/value-stream-outage-to-restore-ff6xme/value-streams-value-stream-outage-to-restore-ff6xme.yaml", "dea:metric-mean-time-to-restore-service"),
    ("entities/v1-alpha/value-stream-discharge-to-bill-3k7wbb/value-streams-value-stream-discharge-to-bill-3k7wbb.yaml", "dea:metric-clinical-documentation-completion-time"),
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
    actual = {(r.get("source_artifact"), r.get("target_entity")) for r in refs}
    errors = []
    if summary.get("references") != len(EXPECTED) or len(refs) != len(EXPECTED):
        errors.append(f"expected {len(EXPECTED)} references, got {len(refs)}")
    if len(actual) != len(refs):
        errors.append("duplicate source-artifact/target reference pairs found")
    if actual != EXPECTED:
        errors.append(f"reference set mismatch: missing={sorted(EXPECTED-actual)}; unexpected={sorted(actual-EXPECTED)}")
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
