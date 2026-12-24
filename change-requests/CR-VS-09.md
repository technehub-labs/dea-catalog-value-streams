# CR-VS-09 — Served-party references and stage-actor qualification

| Field | Value |
|---|---|
**Status**: Merged (PR #25); served-party tranche executed and qualified.

| Target repository | `technehub-labs/dea-catalog-value-streams` |
| Author | Emmanuel A. Otchere |
| Original date | 2026-10-28 |
| Execution tranche | 2026-12-24 |
| Depends on | CR-VS-07 (merged, PR #9); `dea-catalog-actors` issue #9 (six generic party archetypes admitted) |
| Method | CR-CATALOG-STRUCT-01; CR-VS-03 §4/§7; CR-VS-07; CR-VS-10 id-snapshot convention |

## 1. Scope and dependency resolution

At execution, the Value Streams catalogue contains 111 canonical records. Actors issue #9 requested generic served-party archetypes for ten named generic streams. The Actors catalogue now admits all six required archetypes as canonical, active `Actor` records. The exact identifiers below were read from its `CATALOG.yaml` and entity records at source commit `ac474595ff12eb742ff00e89ea7b6867e2c97677`.

This execution deliberately covers the ten issue #9 consumer streams only. It does not infer that the six archetypes are valid served parties for the other 101 records.

## 2. Served-party mapping

| Value stream | Served-party Actor ID |
|---|---|
| Order to Cash | `actors:actor-customer-dsay5c` |
| Issue to Resolve | `actors:actor-customer-dsay5c` |
| Contract to Renewal | `actors:actor-customer-dsay5c` |
| Return to Credit | `actors:actor-customer-dsay5c` |
| Procure to Pay | `actors:actor-supplier-w3p9p8` |
| Hire to Retire | `actors:actor-employee-mxc2nv` |
| Acquire to Retire | `actors:actor-internal-asset-custodian-z7xx8v` |
| Concept to Launch | `actors:actor-market-segment-qzpgu2` |
| Plan to Forecast | `actors:actor-governance-stakeholder-yxf6cd` |
| Record to Report | `actors:actor-governance-stakeholder-yxf6cd` |

For each of the ten records, `customer_ref` now carries the exact admitted Actor ID. Record versions advance from `1.3.0` to `1.4.0`; content-addressed IDs, directories and filenames remain unchanged. No `actor_refs` have been populated.

## 3. Actors snapshot and referential-integrity gate

The consumer repository vendors the complete nine-ID canonical Actor set from the Actors catalogue, not just the six IDs used by this tranche. The snapshot records its source commit and refresh date at `tools/id-sets/actors-ids.txt`. `scripts/check_referential_integrity.py` now loads this snapshot as the offline fallback for the already-supported `actors:` namespace. A sibling checkout or catalogue index continues to take precedence when available; an unavailable namespace remains fail-closed.

## 4. Documentation

The entity documentation generator now renders `customer_ref` as a Served party line linked to the Actors catalogue. The ten affected entity READMEs are updated in this change. Research notes and evidence-register entries are unchanged; no new evidence claims are introduced.

## 5. Stage-actor work explicitly deferred

The `actor_refs` slot remains reserved for actors that perform or participate in a value stage, not the party served by the stream. The six admitted archetypes establish served-party references; they do not establish the operating actors for individual stages. Stage-actor population therefore remains deferred until appropriate operating Actor records are admitted and stage participation is evidenced. No served-party Actor is reused as an operating actor merely because it is available.

## 6. Non-goals

- No Actor authorship or mutation in `dea-catalog-actors`.
- No changes to the ValueStream schema or metamodel relationship semantics.
- No references are added to the other 101 ValueStream records.
- No reverse references or catalogue back-links are introduced.
- No changes to stage-level `actor_refs`.

## 7. Qualification criteria

- All 111 ValueStream records pass schema validation.
- All ten `customer_ref` values resolve against the Actors ID set; no unexpected or duplicate mappings.
- Referential-integrity checks pass with the vendored Actors snapshot in offline mode.
- The ten entity READMEs match generator output.
- `CATALOG.yaml` is regenerated; catalog conformance, allocation validation and all entry checks pass.

## 8. Post-merge qualification

Implementation merged to `main` in PR #25 at merge commit `68696b7e934a200222915db688bb31e70d6e2074` (2026-12-24). The merge commit is the current `main` HEAD and has a verified GitHub signature.

Post-merge GitHub Actions runs on that exact commit all completed successfully:

- `validate-entries` — run [51483237453](https://github.com/technehub-labs/dea-catalog-value-streams/actions/runs/51483237453): schema validation, cross-catalog referential integrity, exact CR-VS-09 served-party acceptance, per-entity documentation freshness, root README statistics and fixture validation all passed.
- `catalog-conformance` — passed.
- `validate-allocation` — passed.
- `metrics-reference-qualification` — passed.

The post-merge record inspection confirms exactly ten approved `customer_ref` mappings, all ten records at version `1.4.0`, the complete nine-ID Actors snapshot, and no stream-level or stage-level `actor_refs` introduced by this tranche. The exact-set acceptance gate passed on `main`; no unapproved served-party mappings were added.

**Disposition:** the served-party portion of CR-VS-09 is executed and qualified. Stage-actor qualification remains explicitly open as a separate dependency- and evidence-gated tranche; this disposition does not close or imply completion of that work.
