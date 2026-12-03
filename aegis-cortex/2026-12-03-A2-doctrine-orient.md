# A2 Daily — 2026-12-03 / retained identity and evidence before success

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A2
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-03
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: a0ae393801bbdf4edb21cc98fcfec7fac0f5735b
Run Identity: zero-entropy-lab/A2/20261203/postmerge-source-orientation
Source Identity: openai/openai-agents-python PR6365, PR6338, PR6377
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: MERGED_INPUT_FRESH_READ / ADDITIONAL_COUNTEREXAMPLE_REVIEW / NO_SDK_EXECUTION
Host Applicability: UNKNOWN
Evidence Class: EXTERNAL_RISK_CLASS / BOUNDED_SOURCE_REVIEW
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: ADDITIONAL_SURFACE_WITHIN_SAME_SOURCE_LINEAGE
Original Execution Status: SOURCE_ORIENTATION_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Task Status: BOUNDED_ORIENTATION / NO_HOST_DECISION
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Original same-day A1: [PR #990](https://github.com/lostlight530/zero-entropy-lab/pull/990).
Final input head: 6443c8b054749131b9cd0981ce026599d51ee942.
Actual merge: a0ae393801bbdf4edb21cc98fcfec7fac0f5735b; merged_at 2026-12-03T05:02:43Z.
Fresh main readback retained full [2026-12-03-A1-reliability-observe.md](2026-12-03-A1-reliability-observe.md).
This formal dependency was satisfied before creating this orientation.
Author-time candidate wording in the input is historical, not current delivery.

## RISK_CLASSIFICATION
External Risk State: EXTERNAL_RISK_SUPPORTED / LOCAL_INCIDENT_NOT_ESTABLISHED
[ZIP PR6365](https://github.com/openai/openai-agents-python/pull/6365): source change accepted upstream; no release availability inferred.
[cleanup PR6338](https://github.com/openai/openai-agents-python/pull/6338): original live-handle/creation-target retention.
[upload PR6377](https://github.com/openai/openai-agents-python/pull/6377): require observed exit zero, not absent status.
One upstream publisher, three mechanism objects; not three independent corroborations.

## ORIENTATION_NOTES
- Limited indexing is conditional: archive_limits absent or max_members=None selects ordinary ZipFile.
- Counterexample: disabling one member bound does not establish every other bound is disabled.
- Root entries are skipped from extractable-member count, but their successor offsets still influence overlap checks.
- Additional inspected test source compares original and limited successor offsets with root at three positions.
- Those test cases are source observations, not newly executed regression tests.
- A two-pass directory scan trades additional reads for bounded retained index state; no local performance claim.
- Cleanup pins original live container ID before shutdown rather than trusting subsequently edited state.
- Adopted existing containers still derive volume names from saved state; no cross-process ownership theorem.
- A trusted resource identifier does not independently grant present delete permission.
- An upload can finish transmitting while its writer's terminal status is unknown.
- Missing status is rejected; this does not prove absence of an already committed write.
- Rejection therefore does not authorize blind replay of a non-idempotent operation.
- A successful remote command still needs object-matched content/postcondition evidence.
- Named-pipe simulation is not native Windows Docker validation.
- Linux results attributed by upstream authors remain their runs, not ours.

## Local Applicability
No local SDK deployment, container incident, adopted-container population or effected production object established.
No integration requirement or severity score follows from source relevance.
Local bounded SQLite/identity studies elsewhere keep their own task and evidence identity.

## Remaining Uncertainty
Private ZIP API compatibility across supported Python versions.
Real Windows named-pipe end-to-end behavior.
Actual orphan-resource retention after cancellation.
Historical versus current authorization of an adopted cleanup target.
External side-effect reconciliation following an unavailable terminal status.

## NO_DECISION_SECTION
NO_DECISION / NO_HOST_PROMOTION.
Keep resource bound, parser validity, target identity, current authority, command completion and semantic completion separate.

## EVIDENCE_DELTA
NEW_EVIDENCE: merged input custody plus selected offset-preservation and missing-status regression source.
CORRECTED_INTERPRETATION: source acceptance is not observed release installation or deployment.
UNCHANGED_BOUNDARY: implementation source != our execution != host applicability.
NEW_COUNTEREVIDENCE: unbounded opt-out, adopted-resource branch and indeterminate-status prior-effect ambiguity.
UNKNOWN_RETAINED: runtime matrix, ownership authority and external outcomes.
NEXT_RETEST_CONDITION: separately authorized pinned SDK environment with observed resource/effect receipts.

## NEXT_HANDOFF
W49 and December remain OPEN; no Independent, D or natural-month final credit.

## BOUNDARY_CHECK
Only this new research record; no host code, frontend, formal data, archives, dependencies, Actions or scheduler changes.
