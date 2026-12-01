# A2 Daily Aegis Orient — 2026-12-01 / committed copy versus caller outcome

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A2
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-01
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: a097d48beb58874fe1bc2b464351b8843a4fbfc2
Run Identity: zero/aegis/A2/20261201/released-transaction-boundary
Source Identity: openai/openai-agents-python PR 6259 / v0.26.1 / a1e3ff23802b4bc707b0fc8ed4b3171edd132bc4
Source Authority For Claim: FIRST_PARTY_RELEASE_AND_PATCH
Independent Verification: FRESH_MERGED_A1_READBACK / RELEASE_TAG_AND_SOURCE_REVIEW / SDK_NOT_EXECUTED
Host Applicability: UNKNOWN
Evidence Upgrade Basis: RELEASE_TARGET_CUSTODY / NO_LOCAL_INCIDENT_PROMOTION
Original Execution Status: BOUNDED_SOURCE_ORIENTATION_EXECUTED
Current Path Status: DRAFT_CANDIDATE_NOT_MERGED_AT_AUTHORING
Evidence Class: EXTERNAL_RISK_CLASS
Local Incident Evidence: NOT_ESTABLISHED
Local Repository Evidence: NONE_FOR_THIS_UPSTREAM_FAILURE
Existing Defense: UNKNOWN
Measured Effectiveness: NOT_COMPUTED
Task Status: BOUNDED_ORIENTATION / NO_HOST_DECISION
Write Scope: aegis-cortex/2026-12-01-A2-doctrine-orient.md
Host Kernel Modification: NO
Boundary Violation: NO

## INPUT_RECORD
- Original Native A1 [PR #980](https://github.com/lostlight530/zero-entropy-lab/pull/980) is merged at the fresh main above.
- Full 2026-12-01-A1-reliability-observe.md read back at blob 93ebd77d27bf1b6fea82736497184411034555d9. Original author-time candidate statement retained.
- This Native Aegis A2 is not the ten-repository Independent A2. Ballast and host kernel remain independent surfaces.

## RISK_CLASSIFICATION
- External Risk: [PR 6259](https://github.com/openai/openai-agents-python/pull/6259) merged at 080369d893d298d5ca1e900b871c1f7753cdd880 and appears in [v0.26.1](https://github.com/openai/openai-agents-python/releases/tag/v0.26.1). Exact tag commit a1e3ff23802b4bc707b0fc8ed4b3171edd132bc4.
- The inspected patch resolves the first matching turn against captured branch state inside the copy's write transaction. Failed matching is intended not to consume a branch name.
- Local Evidence: no Zero reproduction or matching installed SDK established. Local Applicability: UNKNOWN.
- Remaining Uncertainty: cancellation, durable pointer state, caller acknowledgement and external effects are distinct from the matched-copy transaction.
- Publisher explicitly states a branch may commit after caller cancellation and this path no longer calls two formerly overridable methods. Acceptance does not eliminate those compatibility/observability boundaries.

## ORIENTATION_NOTES
- Same-source release and PR are one lineage. Re-reading author tests is not independent execution.
- Author reports forced-race, retry and competing-writer checks; these are author claims, not our SDK run or local defense effectiveness.
- Counterexample: caller receives cancellation while durable copy exists. Blind retry can conflict with name/lifetime state even though transaction-scoped selection is fixed.
- Counterexample: downstream code depended on overridden find_turns_by_content or create_branch_from_turn. New internal routing can bypass that extension point without falsifying the targeted race fix.
- Yesterday's scratch SQLite experiment remains its own bounded evidence; not reclassified as production SDK or Zero execution.
- No new diagnostic framework, dependency change, live API call or host persistence write was performed.

## NO_DECISION_SECTION
NO_DECISION / NO_HOST_PROMOTION. Require separate selection, copy, pointer and authoritative outcome receipts before any completion claim.

## EVIDENCE_DELTA
- NEW_EVIDENCE: immutable release target and fresh merged Native A1 custody.
- CORRECTED_INTERPRETATION: issued fix narrows a race; cancellation outcome and extension compatibility are not implied by that fix.
- UNCHANGED_BOUNDARY: EXTERNAL_RISK != LOCAL_INCIDENT != EXISTING_DEFENSE != MEASURED_EFFECTIVENESS.
- NEW_COUNTEREVIDENCE: documented cancellation-after-commit and override bypass.
- UNKNOWN_RETAINED: Zero applicability, actual SDK/provider behavior and recovery effectiveness.
- NEXT_RETEST_CONDITION: authorized pinned SDK with forced switch/replacement, cancellation around commit, failed-name reuse, pointer readback and extension-hook controls.

## NEXT_HANDOFF
W49 remains OPEN; W48 is not regenerated. November monthly work remains separate. Do not rewrite November proposal-time states after later merge.

## BOUNDARY_CHECK
Only this new Aegis document. Structural checker cannot prove external correctness. No kernel, data, hash chain, archive, frontend, Actions or scheduler change.
