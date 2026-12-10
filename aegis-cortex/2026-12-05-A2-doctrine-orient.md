# A2 Daily — 2026-12-05 / preserve policy, not just state shape

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A2
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-05
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 3542523f60cb2f3970185375cde7484b4827d6da
Run Identity: zero-entropy-lab/A2/20261205/postmerge-counterexamples
Source Identity: ADK b207369 + b454d28; OpenAI 2f8a270
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SELECTED_PATCH_REVIEW / SDK_NOT_EXECUTED
Host Applicability: NOT_ASSESSED_FOR_ADOPTION / NO_HOST_CHANGE
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: IMPLEMENTATION_DELTA_WITH_DECLARED_TESTS / TWO_PUBLISHERS
Original Execution Status: BOUNDED_ORIENTATION_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Same-day source record: [2026-12-05-A1-reliability-observe.md](2026-12-05-A1-reliability-observe.md)
Original same-day observation: [#1003](https://github.com/lostlight530/zero-entropy-lab/pull/1003).
Final head: 322b67d7baea4596ed5d935939e8a7a5179d52cc.
Actual merge: 3542523f60cb2f3970185375cde7484b4827d6da.
Fresh main read: 3542523f60cb2f3970185375cde7484b4827d6da; owning input retained exactly.
This is Native orientation, not ten-repository Independent A2.

## RISK_CLASSIFICATION
External Risk: resume input from the wrong owner or inherited rerun policy can change recovery behavior; a preserved provider error does not determine external effects
- [ADK resume-input restoration](https://github.com/google/adk-python/commit/b207369167d22d59c8c4e4f5b355335959e1fbf6), b207369167d22d59c8c4e4f5b355335959e1fbf6, commit time 2026-12-04T20:46:10Z.
- [ADK item rerun-policy copy](https://github.com/google/adk-python/commit/b454d287d4695307b3584bbc8361eb686f157241), b454d287d4695307b3584bbc8361eb686f157241, commit time 2026-12-04T21:51:32Z.
- [OpenAI response-shape failure boundary](https://github.com/openai/openai-agents-python/commit/2f8a270dc9f580098a5eac33d0755655ef2467c4), 2f8a270dc9f580098a5eac33d0755655ef2467c4, commit time 2026-12-04T23:06:51Z.
Two publisher lineages; selected implementation/test source, not local SDK execution.

## ORIENTATION_NOTES
1. A timestamp can preserve order while losing invocation membership; a matching time is not a causal-parent receipt.
2. Input text copied from another parallel branch is a counterexample to text-equality based recovery.
3. Restoring every earlier event can import rewound or stale-invocation content; absence of eligible active input must remain a skip.
4. A wrapper may need rerun=True to coordinate pending children while a completed child retains rerun=False.
5. Explicit False, implicit default False and a resolved outer True are three distinct policy states.
6. A clone that preserves public type and outer flag can still change the allowed item execution trace.
7. Preserving explicit override needs a positive True control; forcing every child False would also be incorrect.
8. A non-streaming request receiving a streaming-shaped response is a local protocol mismatch, not proof of provider non-execution.
9. Cleanup failure must not erase the primary diagnostic, but retaining exception type alone does not establish safe retries.
10. Removing rejected response references from traceback locals limits that exposure surface; it is not a full privacy proof.

## Local Applicability
Reliability doctrine candidate: classify context misbinding, policy-copy drift and response/effect ambiguity separately; one mitigation cannot discharge all three.
No host package, runtime, NEXUS pipeline or credential changed.
No local incident or affected deployment population established.

## Remaining Uncertainty
External SDK regressions, provider variants, cancellation interleavings and released-version uptake NOT_EXECUTED.
Upstream tests constrain declared examples, not all histories.
Same-assistant review is not independent Human Review.

## NO_DECISION_SECTION
NO_HOST_PROMOTION. Retain candidate predicates before adoption:
- active invocation and branch match;
- explicit versus default item policy retained;
- local diagnostic and authoritative remote effect evaluated separately.

## EVIDENCE_DELTA
NEW_EVIDENCE: actual merged input custody and fresh main retention.
CORRECTED_INTERPRETATION: state shape, timestamp order and exception compatibility are not semantic equivalence.
UNCHANGED_BOUNDARY: source review != SDK reproduction != host adoption.
NEW_COUNTEREVIDENCE: cross-branch identical text, outer/item flag divergence, cleanup after an unknown remote effect.
UNKNOWN_RETAINED: real deployment incidence and complete behavioral coverage.
NEXT_RETEST_CONDITION: pinned runtime with distinct invocation/branch, explicit/unset and authoritative effect controls.

## NEXT_HANDOFF
W49 and December remain OPEN. No weekly/monthly FINAL, D-series or Independent task credit.

## BOUNDARY_CHECK
Only this new orientation record; no host runtime, archives, dependencies, Actions, permissions or frontend change.

## Same-day cloud continuation — five-day reliability boundary

ChatGPT cloud reviewer, 2026-12-05; the original Native A2 identity and NO_HOST_PROMOTION remain unchanged.

- [Dec01 A2](2026-12-01-A2-doctrine-orient.md): transaction selection/copy/pointer/outcome receipts are separate; release acceptance is not local reliability.
- [Dec02 A2](2026-12-02-A2-doctrine-orient.md): exact denial survives later default changes only if decision and scope survive save/restore; #995 repaired earlier author-time metadata, not host behavior.
- [Dec03 A2](2026-12-03-A2-doctrine-orient.md): allocation limits, live resource ownership and terminal completion are distinct checks.
- [Dec04 A2](2026-12-04-A2-doctrine-orient.md): authenticated principal, authorization, retry identity and effect outcome must not be collapsed; #1001 retained external-risk scope.
- Dec05: invocation membership and explicit/default policy provenance refine replay eligibility. The ADK duplicate guard tolerates missing invocation IDs while anchor selection filters mismatched IDs when current ID is present; compatibility does not establish authority.

Proposed risk control: combine the current generation predicate with request digest and authenticated scope at the effect boundary. The same-day [Ballast owner](../ballast/records/2026-12-05.md) contains a synthetic SQLite comparison; it is a separate authored fixture, not kernel evidence or proof of independently enforced authority. A lost response remains unresolved until authoritative effect readback even if all local recovery predicates pass.

EXTERNAL_RISK / LOCAL_INCIDENT_NOT_ESTABLISHED / EXISTING_DEFENSE_NOT_ASSESSED / MEASURED_EFFECTIVENESS_NOT_ESTABLISHED. No host mutation, external SDK execution, adoption or new Native/period credit.
