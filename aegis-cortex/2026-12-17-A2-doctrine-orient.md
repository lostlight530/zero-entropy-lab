# A2 — 2026-12-17 / 取消传播不等于清理完成

## CORTEX_RUN_HEADER
Task ID: A2
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-17
Logical Timezone: Asia/Shanghai
Execution Time UTC: 2026-12-16T17:05:42.087Z
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Knowledge Source: PINNED_PRIMARY_IMPLEMENTATION_PATCH
Network Status: AVAILABLE_FOR_SELECTED_SOURCE
Source Status: VERIFIED_SOURCE_SCOPE
Task Status: SUCCESS
Source Identity: openai/openai-agents-python@9d839c474599dfd4b2490a527f99c4126fe80bff
Source Authority For Claim: PRIMARY_IMPLEMENTATION_SOURCE
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Independent Verification: SOURCE_REVIEW_ONLY / UPSTREAM_TESTS_NOT_EXECUTED
Host Applicability: NOT_ESTABLISHED / NO_HOST_ADOPTION
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: NEW_PINNED_SOURCE_RELATIVE_TO_DEC16_OBSERVATION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: LOCAL_CANDIDATE_AT_AUTHORING
Repository Inspection: RESEARCH_SURFACE_ONLY
GitHub Actions Inspection: NOT_PERFORMED_FOR_RESEARCH
Write Scope: aegis-cortex/2026-12-17-A2-doctrine-orient.md
Boundary Violation: NO
Host Repository Change: NO

Input Status: SAME_DAY_ORIGINAL_MERGED_AND_REREAD

## INPUT_RECORD
Same-day input: [2026-12-17-A1-reliability-observe.md](https://github.com/lostlight530/zero-entropy-lab/blob/3881961cf338aec1f6918920b57a593f11117194/aegis-cortex/2026-12-17-A1-reliability-observe.md)
Original PR: 1084; final head fbc5ec11581862257bf7227920d7648696c7d8b9; merge 3881961cf338aec1f6918920b57a593f11117194; fresh main 3881961cf338aec1f6918920b57a593f11117194; blob fd0cfb050336b84d09758244c69034fc3174b0d5
Earlier W50 handoff and November no-promotion baseline remain in force within the research scope

## RISK_CLASSIFICATION
Classification: watchlist
External Claim: pinned implementation widens teardown finally coverage
Local Evidence: NO_LOCAL_INCIDENT_EVIDENCE
Verification Status: independent language semantics checked; upstream tests NOT_EXECUTED
Verification Sources: https://docs.python.org/3.12/library/asyncio-task.html#task-cancellation
Source identity: Python 3.12 documentation / Task Cancellation section, checked Dec17
Claim support: CancelledError subclasses BaseException; try/finally is recommended; normally re-propagate cancellation after cleanup
Independence: CPython language documentation and SDK code are distinct evidence roles, not two runtime replications

## ORIENTATION_NOTES
The added finally changes which cleanup is attempted during cancellation propagation. It does not assert that every awaited cleanup finishes, nor that remote side effects roll back. Catching Exception alone does not catch CancelledError in this Python version. Repeated cancellation and process termination remain separate counterconditions
Repository Record Comparison: Dec16 separates terminal/effect receipts; today's update adds teardown reachability without invalidating that distinction

## Local Applicability
Research analogy only; no host runtime version, incident or adoption established
Remaining Uncertainty: actual installed dependencies, repeated cancellation, authoritative effect and crash behavior NOT_VERIFIED
Measured defense effectiveness: NOT_MEASURED

## COUNTEREVIDENCE_AND_RETEST
A single cancellation with released source-test gates can finish cleanup while a second cancellation at its await can interrupt it. A terminal cancelled task does not prove receiver reversal
Retest with exact SDK revision, four interruption stages, repeated cancellation and receiver-side evidence. No such upstream replay here

## NO_DECISION_SECTION
No host architecture, deployment, permission, retry policy or long-term memory decision
One publisher's tests remain its own evidence; the Python specification does not certify SDK execution

## NEXT_HANDOFF
Carry narrowed source claim and new cancellation countercondition to W51 synthesis; W51/December OPEN. No extra weekly rerun or monthly closure

## BOUNDARY_CHECK
Only today's research record, no host changes, archive rewrite, external service invocation, dependency or private control content
