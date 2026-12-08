# A2 — 2026-12-08 / Rejection timing is not retrospective authorization

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A2
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-08
Logical Timezone: Asia/Shanghai
Execution Date: 2026-12-08
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: b3309f643e70b0e37e37ae86c4fdd79329d33671
Run Identity: zero-entropy-lab/A2/20261208/guardrail-order-and-span-identity
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Source Identity: OpenAI 3803b782 + 82a58166; Anthropic c7000d81
Source Authority For Claim: PINNED_IMPLEMENTATION_TEST_AND_RELEASE_SOURCE
Independent Verification: SOURCE_REVIEW_ONLY / UPSTREAM_TESTS_NOT_EXECUTED
Host Applicability: NO_HOST_ADOPTION_ESTABLISHED
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: NEW_PINNED_PATCHES / NO_RUNTIME_PROMOTION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Input: [same-day Native A1](2026-12-08-A1-reliability-observe.md).
Original PR #1024; final head 1bc848dc54edec8f35820dc1a3d51ed8ecb3b993; merge b3309f643e70b0e37e37ae86c4fdd79329d33671; fresh main b3309f643e70b0e37e37ae86c4fdd79329d33671.
Exact original upstream content read back after merge; this is not Independent A2.

## RISK_CLASSIFICATION
- [OpenAI delegated input-guardrail change](https://github.com/openai/openai-agents-python/commit/3803b782ef9be56c9b1d68f42e340b0e8fbb3f7a), 2026-12-07T20:28:59Z / Dec08 Shanghai; pinned implementation and test source, tests inspected not executed here.
- [OpenAI opt-in tool-call tracing](https://github.com/openai/openai-agents-python/commit/82a58166a54666fd5c9db9b0667d82bd40371ef2), 2026-12-07T23:10:57Z / Dec08 Shanghai; same publisher, not independent corroboration.
- [Anthropic SDK 2.18.0 release source](https://github.com/anthropics/anthropic-sdk-python/commit/c7000d81a2ebb2c449b4b46d4aa70718e1ee5df5), 2026-12-07T18:34:26Z; second publisher addressing different propositions, changelog not runtime evidence.
External Evidence: pinned source and regression bodies, not an external SDK execution.
Local Observation: authored four-path event-order study only, no host incident.

## ORIENTATION_NOTES
1. Delegated agent-as-tool runs capture a parent guardrail gate; child model/tool turns wait for its tracked task before starting.
2. Parent-task cancellation remains parent-owned through asyncio.shield; this is not a distributed cancellation or external effect rollback guarantee.
3. Validator agents invoked from an input check use a reset gate scope so that they do not wait for the verdict they themselves must compute.
4. The streamed run-loop change waits before a continuing speculative turn and preserves executed call/output records on rejected non-resumable state.
5. The inspected streamed regression deliberately executes its first ordinary tool before releasing the parallel input guardrail. Rejection prevents continuation; it does not retroactively prevent that first effect.
6. The delegated regression checks child model/tool inactivity while the parent verdict is pending, in streaming and non-streaming combinations; this is an asserted source test, not our upstream run.
7. The tracing callback opts in by processor override; an ordinary processor receives no added shared-span call-ID field or export.
8. A callback can be delivered for a call later blocked by a guardrail or approval. A new span after approval can reuse the same call ID; correlation is not effect occurrence or uniqueness.
9. The callback treats call IDs as untrusted and potentially sensitive even when trace_include_sensitive_data=False. Do not copy example values into unrestricted logs.
10. The Anthropic release notes distinguish dropped-connection API errors from errors raised by caller code, and mark sensitive repr values separately from direct attribute access.
11. Release existence does not establish that any host installed that version or measured safety, latency, memory durability or adoption.
The source's ordinary speculative first tool can occur before reject, unlike the gated delegated child.
Protecting continuation is not retroactive prevention or compensation of an existing effect.

## Reasoning and applicability
Underlying Mechanism: parent-task gate, scoped validator execution and attempt/span-bound tracing.
Host Applicability: external source mechanism; no installed-host exposure or defense effectiveness measured.
Remaining Uncertainty: authority freshness, sink occurrence, task completion, deployed version and real cancellation.

## NO_DECISION_SECTION
NO_HOST_PROMOTION.
External Risk: treating rejection or callback correlation as a complete action/effect witness.
Local Incident: NOT_ESTABLISHED.
Existing Defense: NOT_MEASURED.
Measured Effectiveness: NOT_COMPUTED.

## EVIDENCE_DELTA
NEW_EVIDENCE: actual original Native A1 merge and fresh-main readback, plus counterexamples separated by execution path.
CORRECTED_INTERPRETATION: callback, first effect, authorization, continuation and completion are independent obligations.
UNCHANGED_BOUNDARY: no provider or distributed effect execution, no reliability rate.
NEW_COUNTEREVIDENCE: callback for a blocked call; same call ID in a resumed span; ordinary effect before rejection.
UNKNOWN_RETAINED: cross-service race, authority timing and end-to-end recovery.
NEXT_RETEST_CONDITION: matched build plus actual effect sink, policy authority, cancel and approval/resume traces.

## NEXT_HANDOFF
W50 and December OPEN; no new A3/A4 settlement or month-close credit.

## BOUNDARY_CHECK
Only this new research artifact. No original Jules history, host implementation, dependencies, workflows, frontend, archive or credentials changed.

Local Applicability: no local incident or installed-version evidence established; host change not proposed
