# A2 — 2026-12-20 / 组内取消不能回滚先前标记

## CORTEX_RUN_HEADER
Task ID: A2
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-20
Logical Timezone: Asia/Shanghai
Agent: Relay / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: SUCCESS
Source Identity: Python 3.12 asyncio TaskGroup and gather
Source Authority For Claim: PRIMARY_LANGUAGE_LIBRARY_DOCUMENTATION
Evidence Class: EXTERNAL_API_DOCUMENTATION / BOUNDED_LOCAL_COUNTERCONTROL
Independent Verification: DISTINCT_LOCAL_CONTROL / NO_INDEPENDENT_RUNTIME_REPLICATION
Host Applicability: NOT_ESTABLISHED
Local Incident Evidence: NOT_ESTABLISHED
Original Execution Status: SOURCE_AND_CPYTHON_COUNTERCONTROL_COMPLETE
Current Path Status: LOCAL_CANDIDATE_AT_AUTHORING
Boundary Violation: NO
Host Repository Change: NO

## INPUT_RECORD
[A1 retained from main](2026-12-20-A1-reliability-observe.md), original [PR #1102](https://github.com/lostlight530/zero-entropy-lab/pull/1102), merged 2026-12-20T02:03:14Z; head `6f9e59ffc71e0169f8377b3246a33ffd708f9497`; merge and fresh base `1b0603de64f9152bb68ec7385b210f60397f8dbb`; blob `d14781a891cb9bf78d0ca61791c1df22be8fe6ac` matched the original PR head in bytes and Git identity before execution
Execution UTC: 2026-12-20T02:04:23.068830+00:00; Asia/Shanghai: 2026-12-20T10:04:23.068830+08:00

## RISK_CLASSIFICATION
External Claim: TaskGroup cancels other active members and waits on group exit after a member raises a non-cancellation error; this does not prove reversal of prior effects
Local Evidence: CPython 3.12.16 with two Event-gated coroutines and an in-process trace list, not a production incident
Remaining Uncertainty: remote worker, process or recipient outcomes; durable receipts, retry authority and reversal semantics

## ORIENTATION_NOTES
[TaskGroup](https://docs.python.org/3.12/library/asyncio-task.html#task-groups) and [gather](https://docs.python.org/3.12/library/asyncio-task.html#asyncio.gather) are complementary contracts from the same publisher; not independent replication
Each run waited for sibling entry before raising ValueError. At the default gather exception boundary the sibling was pending and not cancelled; explicitly releasing and awaiting it produced effect-after, finally. In a TaskGroup with the sibling still gated, the grouped exception reached the observer after sibling termination, done=true and cancelled=true, trace finally. Adding an in-memory effect-before marker ahead of the sibling's wait changed the final trace to effect-before, finally while terminal cancellation remained true
Three of three aggregate assertions passed. The marker is an ordinary local list write, not an external effect. No retries, receiver, real credentials or persistence were exercised

## Local Applicability
Read terminal sibling status independently of a propagated error. Reversal or compensation needs a separate evidence object; a cancelled sibling is not automatic retry authorization

## NO_DECISION_SECTION
No adoption, production policy or doctrine change. W51 and December remain open

## NEXT_HANDOFF
Keep failure propagation, terminal cancellation and effect receipts separate when a future test involves durable receivers

## BOUNDARY_CHECK
One orientation record only; no runtime, schedule, workflow, archive or dependencies changed
