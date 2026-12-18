# A2 — 2026-12-18 / 重试配置不等于重放授权或执行

## CORTEX_RUN_HEADER
Task ID: A2
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-18
Logical Timezone: Asia/Shanghai
Execution Time UTC: 2026-12-18T02:44:59.389Z
Execution Time Asia/Shanghai: 2026-12-18T10:44:59.389+08:00
Agent: Relay / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Knowledge Source: SAME_DAY_ORIGINAL_AND_PINNED_PRIMARY_CONTROL_FLOW
Network Status: AVAILABLE_FOR_SELECTED_SOURCE
Source Status: VERIFIED_SOURCE_SCOPE
Task Status: SUCCESS
Source Identity: openai/openai-agents-python@c54651c7b0300ea10f5c8c531799b780055dae0d
Source Authority For Claim: PRIMARY_IMPLEMENTATION_FOR_EXACT_RETRY_PATHS
Evidence Class: EXTERNAL_SOFTWARE_SOURCE / INHERITED_LOCAL_PREDICATE_RESULT
Independent Verification: DISTINCT_CODE_PATH_REVIEW / SAME_PUBLISHER / UPSTREAM_SUITE_NOT_EXECUTED
Host Applicability: NOT_ESTABLISHED / NO_HOST_ADOPTION
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: RETRY_SUPPRESSION_CALL_SITE_AND_REPLAY_GATE_CROSSCHECK
Original Execution Status: BOUNDED_ORIENTATION_SOURCE_REVIEW_EXECUTED
Current Path Status: LOCAL_CANDIDATE_AT_AUTHORING
Repository Inspection: RESEARCH_SURFACE_ONLY
GitHub Actions Inspection: NOT_PERFORMED_FOR_RESEARCH
Write Scope: aegis-cortex/2026-12-18-A2-doctrine-orient.md
Boundary Violation: NO
Host Repository Change: NO

Input Status: SAME_DAY_ORIGINAL_MERGED_AND_REREAD
Upstream PR: 1089
Fresh Main: fc3a20877acd69f7affabc569c1d7a42fdc4ed01

## INPUT_RECORD

- Same-day input: [A1](https://github.com/lostlight530/zero-entropy-lab/blob/fc3a20877acd69f7affabc569c1d7a42fdc4ed01/aegis-cortex/2026-12-18-A1-reliability-observe.md)
- Original PR #1089, head `8f250344986f1d1d3a9760a054c57e4752c71c3c`, merge and fresh main `fc3a20877acd69f7affabc569c1d7a42fdc4ed01`, Git blob `3a69836e856cfc71fbba4730b398e509d90a1470`, merged at 02:44:08Z
- Actual A2 window: 02:44:55.963Z through 02:44:59.389Z; independently reread the fresh branch and exact A1 blob before checking the upstream source
- A1's 10 offline assertions are inherited evidence, not a second runtime execution

## RISK_CLASSIFICATION

Classification: WATCHLIST / NO_ACTIONABLE_HOST_CHANGE
External Claim: requested and resolved budgets differ when omission and zero are confused; a positive budget is not replay authorization or evidence of any previous effect
Local Evidence: PINNED_SOURCE_ASSERTIONS_ONLY / NO_LOCAL_INCIDENT_EVIDENCE
Remaining Uncertainty: installed version, provider attempts, remote effects and operation idempotency NOT_VERIFIED

## ORIENTATION_NOTES

Re-read source blob `490319b7d2b7a64d9769dcf6a2840c44390e722e`. Seven line-level checks passed: [nonstream provider management and pre-event WebSocket signals](https://github.com/openai/openai-agents-python/blob/c54651c7b0300ea10f5c8c531799b780055dae0d/src/agents/run_internal/model_retry.py#L624-L632), [lock compatibility](https://github.com/openai/openai-agents-python/blob/c54651c7b0300ea10f5c8c531799b780055dae0d/src/agents/run_internal/model_retry.py#L645), [stream provider and WebSocket predicates](https://github.com/openai/openai-agents-python/blob/c54651c7b0300ea10f5c8c531799b780055dae0d/src/agents/run_internal/model_retry.py#L759-L760), and [separate veto and approval branches](https://github.com/openai/openai-agents-python/blob/c54651c7b0300ea10f5c8c531799b780055dae0d/src/agents/run_internal/model_retry.py#L472-L493). Different call sites in one upstream source are not independent publisher corroboration

Store requested retry setting, resolved policy, actual attempt receipt and authoritative effect separately. Distinguish omitted, explicit zero and positive budgets. Keep attempt identity and execution scope when counting observed dispatches

## Local Applicability

Documentary and source-slice checks only. No host adoption, incident, provider deployment or verified execution receipt for real provider attempts

## COUNTEREVIDENCE_AND_RETEST

Positive budget can coexist with a replay veto or successful first attempt. Explicit zero still permits the original attempt. One sent request may have an unknown effect. No budget or callback can substitute for the original receipt. Retest with a pinned installed SDK and adapter, matched fixtures changing only omitted versus explicit zero, observed sends, independent receiver receipts and a check against duplicating a non-idempotent action. Upstream suite and live provider calls NOT_EXECUTED

## NO_DECISION_SECTION

No runtime, permission, operational retry or permanent doctrine change

## NEXT_HANDOFF

W51 and December remain OPEN. Preserve this bounded observation for the next eligible synthesis

## BOUNDARY_CHECK

One recurring Aegis Orient record. No change to runtime, Actions, archives, permissions or dependencies
