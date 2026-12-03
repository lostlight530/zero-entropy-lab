# Aegis Native A1 — 2026-12-02 / approval-default drift and preserved explicit denial

## CORTEX_RUN_HEADER
- Cortex: Aegis
- Host Repository: lostlight530/zero-entropy-lab
- Task ID: zero/aegis/A1
- Cadence: Daily
- Loop Stage: Observe
- Logical Date: 2026-12-02
- Logical Timezone: Asia/Shanghai
- Agent: Codex
- Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
- Original Execution Status: PARTIAL_SOURCE_REVIEW / upstream runtime NOT_EXECUTED
- Current Path Status: MERGED_ORIGINAL_RECORD / DOCUMENTARY_CORRECTION_2026-12-03

## INPUT_RECORD
- Source Identity: OpenAI Agents Python v0.26.2, PR6293, issue6072; one upstream lineage
- Source Authority For Claim: upstream source and release acceptance, not local effectiveness
- Independent Verification: source inspection by the same assistant; no independent runtime reproduction
- Host Applicability: UNVALIDATED / no host integration executed
- Evidence Class: EXTERNAL_RISK_RESEARCH
- Local Incident Evidence: NOT_ESTABLISHED

- Identity: zero/aegis/A1, not Independent A1
- Date: 2026-12-02 Asia/Shanghai; producer Codex
- Remote main: c36bef53514d23012c5d0edb9ff9408a07b63275
- State: EXTERNAL_RISK_RESEARCH / LOCAL_INCIDENT_NOT_ESTABLISHED
- Delivery: LOCAL_CANDIDATE_NOT_MERGED
- Prior: [Dec01 A1](2026-12-01-A1-reliability-observe.md)

## Mechanism and falsifiable claim
A per-call deny is historical authority for that call. Updating a tool's default for undecided future calls must not erase that exact decision.
The upstream original report describes reject(c1), then approve(c2, always_approve), followed by resume; old representation could lose c1's rejection.
PR6293 separates exact-call decisions and stored default, including saved/nested state. This source-level repair is not evidence of an incident in Zero.

## EXTERNAL_SOURCE_RECORDS
- Source ID: openai-agents-python-v0.26.2-approval-default
- URL: https://github.com/openai/openai-agents-python/pull/6293
- Evidence Tier: PRIMARY_SOFTWARE_SOURCE_SELECTED_DIFF
- External Evidence: exact-call decision is inspected before default; release and issue share publisher lineage
- Confidence: bounded source-level interpretation only
- Uncertainty: SDK runtime, providers, MCP effects, older readers and local integration NOT_EXECUTED

### Sources and dates
- [Release v0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2), published_at 2026-12-01T18:40:44Z, Shanghai 2026-12-02 02:40:44
- [PR6293](https://github.com/openai/openai-agents-python/pull/6293), merged f59a0893ecd23ce31efae9f258510031e7fea94d
- [Original report6072](https://github.com/openai/openai-agents-python/issues/6072), historical report date 2026-11-18, not today's incident
- Tag commit: 24c238d28c9910d78d6166a91ddb3cc3c3b2efd0

Publication in UTC December1 is Shanghai December2. Report creation in November is not a newly occurring December incident. Release acknowledgement and reporter description differ in framing; no independent security severity assigned here.

## RAW_RELIABILITY_SIGNAL_LOG

### Technical source observations
src/agents/run_context.py reads exact per-call status before default_decision.
src/agents/run_state.py chooses schema1.26 when approval defaults or guarded descendants require it, with1.22 for ordinary snapshots.
Readers-first rollout matters: success loading ordinary1.22 does not establish acceptance of1.26.
Legacy boolean conversion preserves a separate default, but unknown binding cannot manufacture an owner.

## Failure dimensions kept separate
Current default, exact decision, caller identity, restored ownership, rejection reason and compatibility are separate state.
History containing a rejection must not become permission merely because a current tool default is allow.
A current deny default also should not silently erase an existing explicit allow; this is contract preservation, not merely allow/deny polarity.

## NEXT_HANDOFF

### Strong counterexample and boundaries
An implementation preserving exact decisions in RAM may still lose them after serialization or nested restore. Different code paths agreeing on one lossy schema do not independently validate authorization.
Upstream tests and compatibility case counts are author claims. No upstream tests, real tools or service effects executed locally.
No dependency, host policy, credential, scheduler or accepted state changed.
Native A2 formal execution waits for actual original A1 merge plus fresh main; current disposition DEPENDENCY_PENDING.
No stable research-memory promotion, Weekly/Monthly finalization or D audit credit.

## BOUNDARY_CHECK
- Host Repository Change: NO
- Boundary Violation: NO
- Correction Date: 2026-12-03
- Correction Scope: expose the existing record's required fields and section identities, without rerunning or promoting its research.
- Original Delivery: [#985](https://github.com/lostlight530/zero-entropy-lab/pull/985), merged 2026-12-02T04:55:09Z, merge `a40b1ee3f229bf14e3c13280425bbdc366424021`.
- Historical pending/draft text above is author-time metadata. This correction does not fabricate the later orienter's dependency read or independently certify source truth.
