# A1 — 2026-12-19 / 观察超时不等于子任务停止

## CORTEX_RUN_HEADER
Task ID: A1
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Canonical Identity: zero/aegis/A1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-19
Logical Timezone: Asia/Shanghai
Execution Time UTC: 2026-12-19T03:28:25Z
Agent: Relay / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: SUCCESS
Network Status: AVAILABLE_FOR_SELECTED_SOURCE
Source Status: VERIFIED_SOURCE_SCOPE
Source Identity: Python 3.13 series asyncio documentation
Source Authority For Claim: PRIMARY_DOCUMENTATION_FOR_WAIT_AND_CANCELLATION
Evidence Class: EXTERNAL_API_DOCUMENTATION / BOUNDED_LOCAL_CONTROL
Independent Verification: NOT_EXECUTED / SAME_AUTHOR
Host Applicability: NOT_ESTABLISHED
Local Incident Evidence: NOT_ESTABLISHED
Original Execution Status: REAL_LOCAL_CPYTHON_CONTROL_COMPLETE
Current Path Status: LOCAL_CANDIDATE_AT_AUTHORING
Boundary Violation: NO
Host Repository Change: NO

## INPUT_RECORD
Dec18 retry-budget research distinguishes a setting from actual attempts; today's fixture tests the separate inference from an observation deadline to a named task's terminal state
Pinned repository base: 37106092d43220a22fa3e4e47bceded9f929bdb0

## EXTERNAL_SOURCE_RECORDS
Source ID: AEGIS-20261219-PY-ASYNCIO
URL: https://docs.python.org/3.13/library/asyncio-task.html#waiting-primitives
Companion: https://docs.python.org/3.13/library/asyncio-task.html#asyncio.wait_for
Checked UTC date: 2026-12-19
Evidence Tier: PRIMARY_DOCUMENTATION
External Evidence: `wait` uses a pending set without cancelling on timeout; the `wait_for` target can be wrapped with `shield` to preserve the child
Confidence: documented API semantics and actual scoped CPython 3.12.16 control
Uncertainty: no across-version sweep, custom loop, abrupt process termination, detached tool, or external sink
Local Evidence Available: YES / AUTHORED_STDLIB_FIXTURE_ONLY

## RAW_RELIABILITY_SIGNAL_LOG
A single child awaits an unset Event after recording entry; all observations use zero timeout after waiting for that entry. Only the wait boundary differs. Release that same Event after capturing task state

| Wait boundary | Initial observer result | Child done/cancelled at cut | After release |
| --- | --- | --- | --- |
| wait on child | pending set | false/false | result; in-process marker recorded |
| wait_for child | TimeoutError | true/true | CancelledError; no marker |
| wait_for shield(child) | TimeoutError | false/false | result; in-process marker recorded |

Assertion groups cover exact pending membership, expected child states and terminal result/trace. All three completed. Here the cancellation path executes finally but not the marker path. The marker is a list append, not an external effect

## NEXT_HANDOFF
Orient must read the merged original Observe and independently inspect the meaning of a cancellation request, task terminal cancellation and side effects. Preserve one local control family, no external-runtime validation

## BOUNDARY_CHECK
One research record only; no changes to runtime, workflow, schedule, dependency, permission or historical evidence
