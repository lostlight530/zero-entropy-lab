# A2 — 2026-12-06 / typed state and diagnostic limits

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A2
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-06
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: d50150fc44db5c9e5e006f223bca4847ee03d341
Run Identity: zero-entropy-lab/A2/20261206/postmerge-counterexamples
Source Identity: OpenAI f5b9a6e + c2c518f + 1fe17da
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SELECTED_PATCH_REVIEW / SDK_NOT_EXECUTED
Host Applicability: NOT_ASSESSED_FOR_ADOPTION / NO_HOST_CHANGE
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: THREE_PATCHES_ONE_PUBLISHER / NO_RUNTIME_PROMOTION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Owning input: [same-day A1](2026-12-06-A1-reliability-observe.md).
Original same-day observation: [#1010](https://github.com/lostlight530/zero-entropy-lab/pull/1010).
Final head: c187f0b3d2b845dae37942b2ebd368866da73f0e.
Actual merge: d50150fc44db5c9e5e006f223bca4847ee03d341.
Fresh main read: d50150fc44db5c9e5e006f223bca4847ee03d341; exact input blob retention verified after merge.
This Native orientation is not Independent A2.

## RISK_CLASSIFICATION
- [SQLite null-tail change](https://github.com/openai/openai-agents-python/commit/f5b9a6e8a1efd5d8fe8f3407ac1bce84775ae158), committed 2026-12-05T19:47:34Z.
- [MCP stdio disconnect diagnostics](https://github.com/openai/openai-agents-python/commit/c2c518f991c0abe0df97289a05f2f6cf0d11a1e3), committed 2026-12-05T19:23:50Z.
- [Unix shell workspace entry](https://github.com/openai/openai-agents-python/commit/1fe17dafefd1e72bc99410cb6171d1c6e4cb97e0), committed 2026-12-05T17:19:10Z.
All three are one publisher lineage, not three independent replications. They fall on Dec06 Asia/Shanghai; commit time is not release or deployment time.
Selected implementation and test patches were actually fetched. External SDK, MCP subprocess, macOS sandbox and provider tests NOT_EXECUTED.

External Risk: null-tail truncation, misleading disconnect inference or incorrect cwd assumptions.
Local Incident: NOT_ESTABLISHED.
Existing Defense: NOT_MEASURED.
Measured Effectiveness: SDK_NOT_EXECUTED.

## ORIENTATION_NOTES
1. Null, malformed JSON, empty history and falsey values require typed distinctions; do not translate every falsey result to exhausted history.
2. The storage source preserves false/0/[]/empty-string, but that is not proof of downstream protocol/message schema validity.
3. A storage pop consumes rows; testing only its return value can miss wrong ordering, session isolation or unwanted deletion.
4. Partial-clear recovery requires full ordered-history comparison, not merely equal length or a successful return.
5. A note saying a process may have exited is uncertain diagnostic evidence, not an authoritative process or effect receipt.
6. Keeping error identity and cause is compatible with an unresolved external effect; retry safety needs a separate effect witness.
7. Entering cwd before a background list is not generic permission checking or sandbox containment.
8. Platform-specific source tests cannot be inherited as Windows-native runtime results.
9. All selected patches share one publisher; this orientation adds counterexamples, not independent vendor corroboration.

## NO_DECISION_SECTION
NO_HOST_PROMOTION; no runtime or dependency changes.
Required predicates for a future retest: exact session/item identity and order; typed sentinel contract; primary exception preserved; authoritative tool effect accounting; actual legal platform cwd behavior.

## Local Applicability
Potential review relevance only; affected local deployments and measured defenses are not established.

## Remaining Uncertainty
External SDK, MCP process, provider behavior, compaction under real concurrent interruption and macOS sandbox NOT_EXECUTED.

## EVIDENCE_DELTA
NEW_EVIDENCE: same-day original input is actually merged and freshly retained.
CORRECTED_INTERPRETATION: typed storage policy, protocol validation, diagnostics and effect completion are separate predicates.
UNCHANGED_BOUNDARY: source review is not independent reproduction or local adoption.
NEW_COUNTEREVIDENCE: falsey-but-preserved item; equal-length wrong history; original exception after an unknown effect.
UNKNOWN_RETAINED: deployment incidence, full concurrent traces and release uptake.
NEXT_RETEST_CONDITION: pinned SDK plus ordered-history, exception/effect and platform cwd controls.

## NEXT_HANDOFF
W49 remains an as-of observation until lawful settlement; November monthly receipt gaps stay explicit. No Independent or D-series credit.

## BOUNDARY_CHECK
Only this research record; no code, formal data, archive, dependency, permissions, Actions, scheduler or frontend write.
