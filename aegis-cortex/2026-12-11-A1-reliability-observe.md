# A1 — 2026-12-11 / Cleanup ownership and bounded observations

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A1
Canonical Identity: zero/aegis/A1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-11
Execution Time UTC: 2026-12-11 00:45:13 UTC
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Task Status: SUCCESS
Knowledge Source: pinned upstream patches and test bodies
Network Status: AVAILABLE
Source Status: VERIFIED_SOURCE_SCOPE
Repository Inspection: OWN_CORTEX_ONLY_FOR_RESEARCH
GitHub Actions Inspection: NOT_PERFORMED_FOR_RESEARCH
Write Scope: this new dated file
Boundary Violation: NO
Base Main SHA: c822c02b74470e249f69198c79f4602af8733a29

## INPUT_RECORD
- aegis-cortex/2026-12-10-A1-reliability-observe.md | f277527080ecdcc7c7013a70602cf87bef67a0a2
- aegis-cortex/2026-12-10-A2-doctrine-orient.md | 3211450376e16afb9719748e7d61eb90349c0de0
- aegis-cortex/2026-W49-A4-protocol-act.md | d68b40ca2781a92789bc49b9b2999ad276387388
- aegis-cortex/2026-11-A6-aegis-memorize.md | 5c1334e2452afde19f9b01f55901d0f9890d3db1
Those exact sources were read to compare yesterday's invocation-marker analysis and W49/November no-promotion baseline. No host implementation inference follows.
Search topics: repeated cancellation, traceback ownership, nested approval traversal. Primary commit collection and each selected patch/test body were opened. These are same-publisher source observations, not independent runtime evidence.

## EXTERNAL_SOURCE_RECORDS
- [fix: remove temporary WebSocket handshake data from error tracebacks (#6647)](https://github.com/openai/openai-agents-python/commit/2097fa54c130a44a57e508289185424e2c27efe3) | 2026-12-10T23:05:17Z
- [fix(streaming): Let cleanup finish after repeated cancellation (#6644)](https://github.com/openai/openai-agents-python/commit/31ce7cca873136b501daf02c9e6742076e71fd35) | 2026-12-10T22:36:11Z
- [fix: avoid repeated traversal during nested approval lookup (#6638)](https://github.com/openai/openai-agents-python/commit/bb4ab60ede81550084c471cc9e7eefe97d341d36) | 2026-12-10T19:47:28Z
Publisher: OpenAI. Checked: 2026-12-11 00:45:13 UTC. Evidence tier: primary implementation and tests. Publication dates are commit timestamps, not a release/deployment date. All three timestamps fall on Dec11 Asia/Shanghai. Access: success. Confidence: high for changed source predicates, unmeasured for deployed behavior. Independent publisher count: one.

## RAW_RELIABILITY_SIGNAL_LOG
1. Repeated cancellation during awaited disposal can interfere with cleanup. The source now guards already-immediate state. Added tests wait on a disposal gate and vary cancellation requests; real resource rollback and service-side effects remain unobserved.
2. Handshake frames can retain connection data. Filtering is intentionally ownership-bounded, not global deletion: application frames and prior causes remain. A source test deliberately preserves caller-owned connection context. Privacy and diagnostic preservation are separate predicates.
3. Reusing resolved descendant candidates avoids repeated traversal in a single nested-approval inspection. Cache lifetime and state identity matter; this is not an authorization-result cache across changed policy or execution states.

## EVIDENCE_DELTA
NEW_EVIDENCE: three new pinned source changes beyond Dec10 marker/owner observations.
CORRECTED_INTERPRETATION: cancellation request, cleanup completion, diagnostic filtering, owner lookup and external-effect reconciliation are separate claims.
UNCHANGED_BOUNDARY: no installed upstream SDK execution, provider request, host adoption or production-effect evidence.
NEW_COUNTEREVIDENCE: caller-owned frames intentionally remain; repeated cancellation tests are finite and gated; cached candidates do not grant authority.
UNKNOWN_RETAINED: actual release/install, real cleanup latency, secret retention outside owned prefixes, concurrent-state behavior and receiver effects.
NEXT_RETEST_CONDITION: pin installed build and provider; gate cleanup; inspect owned and application traceback surfaces separately; verify receiver-side effect receipt.

## FAILURE_AND_COUNTEREVIDENCE
External failure mechanism: source-scoped only. Local Incident: NOT_ESTABLISHED. Existing Defense: NOT_MEASURED. Measured Effectiveness: NOT_COMPUTED.
Upstream test bodies were inspected, not executed. None of these changes proves safe retry, permanent stability or independent semantic correctness.

## NEXT_HANDOFF
Same-day orientation must read this exact merged original. Check stop conditions and counterexamples independently, retain one-source-lineage limits. W50/December remain OPEN; no weekly/monthly finalization.

## BOUNDARY_CHECK
Only the new dated Cortex record changes. No host implementation, historical source, archive, runtime, workflow, credentials or permissions changed.
