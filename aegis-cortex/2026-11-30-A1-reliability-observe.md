# A1 Daily Reliability Observe — 2026-11-30 / selection-to-copy identity race

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A1
Canonical Identity: zero/aegis/A1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-11-30
Logical Timezone: Asia/Shanghai
Agent: GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 8fcea3c1c616ee15238e4e4ca475601c793d2618
Run Identity: zero/aegis/A1/2026-11-30/8fcea3c1/branch-selection
Evidence Class: EXTERNAL_RISK_CLASS
Source Identity: openai/openai-agents-python PR 6259 / bb468f057b885fe0497f91828ba12c60618a35a9
Source Authority For Claim: PRIMARY_PROPOSED_PATCH
Independent Verification: EXACT_DIFF_AND_METADATA_READ / SDK_NOT_EXECUTED
Local Incident Evidence: NOT_ESTABLISHED
Local Repository Evidence: NOT_OBSERVED
Existing Defense: UNKNOWN
Measured Effectiveness: NOT_COMPUTED
Host Applicability: UNKNOWN
Evidence Upgrade Basis: BOUNDED_SOURCE_REVIEW
Original Execution Status: SOURCE_REVIEW_EXECUTED / FULL_CHECKER_NOT_EXECUTED
Current Path Status: PROPOSED_DRAFT_PR / NOT_MERGED_AT_AUTHORING
Task Status: BOUNDED_CONDITIONAL_EXTERNAL_RISK / NO_HOST_DECISION
Write Scope: aegis-cortex/2026-11-30-A1-reliability-observe.md
Host Kernel Modification: NO
Boundary Violation: NO

## INPUT_RECORD
- Fresh main, nontruncated tree, open PR and same-date branch search checked; prior A2 blob 527955543b68e82720b9456be53c123ccdb3b9c5. Aegis policy and checker read, checker f557f7ff32687dd8e169dea032a6e11c64804c68.
- New lead from bounded upstream PR discovery since Nov29; W48 closed, November natural-month FINAL not due.

## EXTERNAL_SOURCE_RECORDS
Source ID: SRC-20261130-A01
URL: https://github.com/openai/openai-agents-python/pull/6259
Title: Match SQLite branch content in the copy transaction
Source Publication Time: 2026-11-29T21:18:47Z
Source Revision: bb468f057b885fe0497f91828ba12c60618a35a9; base cecd9eb2152c5b1d617bacb7cedbec726cf7ab45; OPEN / UNMERGED at Shanghai Nov30
Evidence Tier: PRIMARY_PROPOSED_PATCH
External Evidence: exact source and test diff
Confidence: proposed control moves content matching into write transaction; author runtime claims not reproduced
Uncertainty: released exposure, local adoption, cancellation and effect reconciliation

## RAW_RELIABILITY_SIGNAL_LOG
- Previously a content search could return a turn number, then branch copy could resolve that number against a different branch or a replaced turn. The proposed resolver uses the same connection and source branch within the copy transaction, after acquiring a write reservation.
- The proposed regression fixture pauses copy, switches branch or replaces the matching content, expects failure without reserved branch name, then retries successfully.
- A branch ID alone is not a content revision; a turn ordinal alone is not an immutable witness. Successful copy can still be a committed effect even if caller cancellation prevents receipt, according to the PR's stated boundary.
- No actual Zero incident, installed SDK version, defense implementation or measured effectiveness was established.

## Counterevidence Gate
Immutable content-addressed branch/turn snapshots could make split phases sound under a validated contract; transaction scope alone cannot prove actor authorization or caller-visible completion. Failed-match retry safety and cancel-after-commit ambiguity are distinct predicates.

## EVIDENCE_DELTA
- NEW_EVIDENCE: exact transaction-scoped resolver and switch/replacement negative controls in proposed patch.
- CORRECTED_INTERPRETATION: selected ordinal != selected immutable evidence.
- UNCHANGED_BOUNDARY: EXTERNAL_RISK != LOCAL_INCIDENT != EXISTING_DEFENSE != MEASURED_EFFECTIVENESS.
- NEW_COUNTEREVIDENCE: same ordinal can resolve to changed content.
- UNKNOWN_RETAINED: acceptance, actual local applicability, cancellation and durable outcome.
- NEXT_RETEST_CONDITION: pinned SDK and file-backed competing writer, switch, replace, retry and commit/cancel controls with independent readback.

## NEXT_HANDOFF
A2 starts only after exact same-day A1 merge and fresh main read; do not count repeated source as independent evidence.

## BOUNDARY_CHECK
Remote diff/metadata and policy inspection executed. SDK, full checker, Zero runtime NOT_EXECUTED. No host, Ballast or historical writes. Human Maintainer review required.
