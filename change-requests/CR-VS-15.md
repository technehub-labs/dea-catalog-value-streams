# CR-VS-15 — CR-024 Performance Metrics consumer adoption

| Field | Value |
|---|---|
| Status | Merged (PR #23); post-merge qualified on `main` |
| Target repository | `technehub-labs/dea-catalog-value-streams` |
| Author | Emmanuel A. Otchere |
| Date | 2026-12-24 |
| Depends on | CR-VS-08 (executed, PR #14; original 14-reference backfill); owner-approved CR-024 Performance Metrics snapshot |

## 1. Purpose

Convert the existing Value Streams metric links from bare `metric_ref` identifiers into governed, embedded CR-024 `catalog_ref` blocks, and qualify those links against the owner-approved immutable Performance Metrics snapshot.

All 41 existing reference instances are preserved exactly; they comprise 35 distinct metric identifiers reused across 32 ValueStream records. This is a reference-contract adoption, not a new metric-authoring or identifier-migration exercise.

## 2. Consumer reference contract

Each linked metric carries exactly the five fields required by the central CR-024 validator:

```yaml
catalog_ref:
  catalog: urn:opendea:catalog:metrics
  pinned_version: snapshot-2026-12-23
  entity_id: dea:metric-perfect-order-rate
  lifecycle_status: admitted
  role: information
```

Normative constraints:

- `catalog` is `urn:opendea:catalog:metrics`.
- `pinned_version` is the owner-approved governance label `snapshot-2026-12-23`; it is not a published release or semantic version.
- `entity_id` retains the existing `dea:metric-*` identifier without rewriting it.
- `lifecycle_status` is `admitted`; `candidate` is not eligible for new production references.
- `role` is `information`, identifying the referenced Performance Metric as the information specification used to measure the Value Stream.
- The reference is one-way and embedded in the ValueStream-owned metric entry. No reverse reference, target-side adoption assertion, or catalogue hard link is created.

## 3. Immutable source pin

Both historical and current comparison views use the approved bootstrap baseline:

| View | Label | Commit |
|---|---|---|
| Pinned | `snapshot-2026-12-23` | `998808e4f2e614a28c907c88c383abc40e226476` |
| Current | `snapshot-2026-12-23` | `998808e4f2e614a28c907c88c383abc40e226476` |

The source declaration is `CATALOG.yaml → catalog.entities`; the index is a generated projection and the individual sharded metric records remain authoritative. The central validator prepares exact Git checkouts and verifies each checkout HEAD against the declared SHA before resolving references.

## 4. Backfill population

The 41 existing links are migrated in place across 32 ValueStream records:

- Order to Cash: `dea:metric-perfect-order-rate`, `dea:metric-days-sales-outstanding`
- Procure to Pay: `dea:metric-invoice-processing-cycle-time`, `dea:metric-first-time-match-rate`
- Issue to Resolve: `dea:metric-first-contact-resolution`
- Plan to Deliver: `dea:metric-on-time-delivery-rate`
- Hire to Retire: `dea:metric-time-to-hire`, `dea:metric-voluntary-turnover-rate`
- Plan to Forecast: `dea:metric-cash-forecast-accuracy`
- Record to Report: `dea:metric-financial-close-cycle-time`, `dea:metric-financial-restatement-count`
- Contract to Renewal: `dea:metric-net-revenue-retention`
- Return to Credit: `dea:metric-return-rate`
- Acquire to Retire: `dea:metric-asset-utilization-rate`

Unlinked metrics without a catalogued counterpart remain unlinked. No relationship is manufactured to fill those gaps.

Additional existing links outside the original CR-VS-08 first-order backfill are also migrated because they are present in the current canonical population:

- Customs Clearance to Release: `dea:metric-customs-clearance-cycle-time`
- Ship to Consignee: `dea:metric-on-time-delivery-rate`
- Commit to Deploy: `dea:metric-lead-time-for-changes`, `dea:metric-release-frequency`
- Guest Feedback to Standard: `dea:metric-customer-satisfaction-score`
- Loss to Claim Settlement: `dea:metric-claims-leakage-rate`, `dea:metric-claims-frequency-rate`
- Churn Risk to Save: `dea:metric-churn-rate-telecom`
- Checkout to Fulfillment: `dea:metric-on-time-delivery-rate`
- Supplier Reconciliation: `dea:metric-first-time-match-rate`
- Clinical Trial Recruitment: `dea:metric-clinical-trial-enrollment-cycle-time`
- Onboard to Activate: `dea:metric-know-your-customer-onboarding-time`, `dea:metric-onboarding-completion-rate`
- Quote to Bind: `dea:metric-policy-issuance-turnaround`
- Developer Onboard to First Commit: `dea:metric-onboarding-time-to-value`
- Usage to Renewal: `dea:metric-net-revenue-retention`
- Incident to Restore, Trouble to Restore and Outage to Restore: `dea:metric-mean-time-to-restore-service`
- Patient Access to Admission: `dea:metric-door-to-provider-time`
- Order to Activation: `dea:metric-provisioning-cycle-time-telecom`
- Application to Book: `dea:metric-loan-origination-cycle-time`, `dea:metric-loan-application-approval-rate`
- Make to Stock Release: `dea:metric-first-pass-yield`
- Admission to Discharge: `dea:metric-average-length-of-stay`, `dea:metric-readmission-rate-within-30-days`
- Discharge to Bill: `dea:metric-clinical-documentation-completion-time`

## 5. Implementation

- Replace `metrics[].metric_ref` with the five-key `metrics[].catalog_ref` object in the 32 affected authoritative ValueStream records.
- Update the entity JSON Schema and its fixture to enforce the exact catalog, pin label, legacy identifier pattern, admitted lifecycle and information role.
- Extend the local referential-integrity checker to extract the embedded `catalog_ref.entity_id` while retaining legacy parsing for migration diagnostics.
- Add a consumer pin manifest that declares the approved historical/current Metrics pair and the owner's record-selection contract.
- Run the central CR-024 snapshot preparer and offline validator from the pinned governance revision in CI.
- Assert that the report contains the complete 41-reference source-artifact/target-pair set, all resolved against the approved pin, with zero findings and no revalidation requirement.
- Retain the existing local referential-integrity, full entity-schema and fixture checks. Add positive and negative contract tests for valid, malformed, candidate and unresolved references.

## 6. Acceptance criteria

1. All 111 ValueStream records and the schema fixture pass JSON Schema validation.
2. Exactly 41 `catalog_ref` blocks are found by the central CR-024 validator.
3. The source-artifact/target-pair set equals the complete 41-reference acceptance set exercised by `scripts/check_cr024_metrics_report.py`; no duplicate pairs or unexpected targets.
4. All 41 reference instances resolve in the pinned Metrics snapshot with authoritative lifecycle `admitted`.
5. Historical and current snapshots both resolve to the exact approved SHA; no pin drift.
6. The central report contains zero errors, warnings or findings.
7. The local referential-integrity checker passes with the vendored Metrics ID set.
8. No metric identity, definition, ValueStream identity or reverse reference is changed. The generated `CATALOG.yaml` projection is refreshed only for the 32 affected `last_modified` dates and the open change-request count.

A successful scan of zero references is not acceptance evidence. The qualification gate requires the complete 41-reference set.

## 7. Post-merge execution and qualification

PR #23 merged to `main` at `3a82f6c9c486163786aa62d160b08a3b492cb873` on 2026-12-24. The four workflows triggered by the merge commit all completed successfully:

- `validate-allocation` run [51481086572](https://github.com/technehub-labs/dea-catalog-value-streams/actions/runs/51481086572): `allocation / validate` passed.
- `validate-entries` run [51481086106](https://github.com/technehub-labs/dea-catalog-value-streams/actions/runs/51481086106): `validate` passed.
- `catalog-conformance` run [51481086019](https://github.com/technehub-labs/dea-catalog-value-streams/actions/runs/51481086019): passed.
- `cr024-metrics-consumer` run [51481086181](https://github.com/technehub-labs/dea-catalog-value-streams/actions/runs/51481086181): `metrics-reference-qualification` passed.

The retained main-branch qualification artifact reports 41 references, zero errors, zero warnings and zero findings. All 41 historical and current resolutions are `admitted`; both revisions equal `998808e4f2e614a28c907c88c383abc40e226476`; `pin_drift` and `revalidation_required` are false and `rooted_identity_preserved` is true for every reference. This completes the CR-VS-15 acceptance criteria on `main`.
