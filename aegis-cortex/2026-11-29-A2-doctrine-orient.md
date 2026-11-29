# A2 Daily Doctrine Orient — 2026-11-29 / history validation and multiplicity

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A2
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-11-29
Logical Timezone: Asia/Shanghai
Agent: GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: fb9a7b4f780a713603d1bc59d4eaa40dd18ce250
Run Identity: zero-entropy-lab/aegis-cortex/A2/2026-11-29/GPT_NATIVE/fb9a7b4f780a/orientation-01
Evidence Class: EXTERNAL_RISK_CLASS
Source Identity: modelcontextprotocol/python-sdk PR #3948 / 691e7a63ff29c667ecc6f15e758e9d3f969a168d; #3946 / 869eca34feae855ad5367446336aa95851d9f330; issue #3947
Source Authority For Claim: PRIMARY_PROPOSED_PATCH_AND_AUTHOR_FIXTURE
Independent Verification: MERGED_INPUT_READBACK / SOURCE_PATCH_REVIEW / STANDALONE_CONTROL_EXECUTED / SDK_NOT_EXECUTED
Local Incident Evidence: NOT_ESTABLISHED
Local Repository Evidence: NO_LOCAL_RECEIPT_ESTABLISHED
Existing Defense: UNKNOWN
Measured Effectiveness: NOT_COMPUTED
Host Applicability: UNKNOWN
Evidence Upgrade Basis: BOUNDED_STANDALONE_CONTROL / NO_UPSTREAM_ACCEPTANCE_PROMOTION
Original Execution Status: SOURCE_REVIEW_AND_STANDALONE_CONTROL_EXECUTED / FULL_CHECKER_NOT_EXECUTED
Current Path Status: PROPOSED_DRAFT_PR / NOT_MERGED_AT_AUTHORING
Task Status: BOUNDED_SOURCE_ORIENTATION / NO_HOST_DECISION
Write Scope: aegis-cortex/2026-11-29-A2-doctrine-orient.md
Host Kernel Modification: NO
Boundary Violation: NO

## INPUT_RECORD
- Same-day original #963 merged fb9a7b4f780a713603d1bc59d4eaa40dd18ce250; fresh main exact input blob 3dba24f83dfef7d6e2040a02bcaa6f526d80be37 reread. Author-time state retained.
- Current evidence policy reread; previous Orient record read. W48 and November closure NOT_DUE.

## RISK_CLASSIFICATION
- Same-day A1 exact source record reread. #3948 and #3946 both CLOSED / UNMERGED; validation patches differ only in retained spec comment in inspected hunk and identical test blob a3787cf2f155527b225a9aabfeaffd069148f7be. Treat as one proposal lineage, not independent corroboration.
- Issue https://github.com/modelcontextprotocol/python-sdk/issues/3947 OPEN, created 2026-11-28T20:12:17Z; author reports intermediate tool-result/text mixture and mismatched IDs accepted on 77001c9; scope claimed ServerSession and FastMCP; not independently reproduced.
- Full history traversal improves structural coverage versus tail-only. Set comparison loses multiplicity; the standalone counterexample tests only an abstract matching predicate, not actual SDK schema or reachable duplicated IDs. A verified immutable prefix could enable incremental validation; authority and effects remain independent.
- Local incident NOT_ESTABLISHED; existing defense UNKNOWN; measured effectiveness NOT_COMPUTED.

## ORIENTATION_NOTES
- Actual local standalone execution 2026-11-29T04:24:11Z–04:24:16Z, Python 3.13.5; isolated scratch command python a2.py; exit 0, stderr 0 bytes; UTF-8 LF script SHA256 6aec87f5d4c288ea66de62d8b0bac5e34af4c142d4c94c4532e7299312a53c72.
```python
from collections import Counter

def pair(use,result):
    return set(use)==set(result), Counter(use)==Counter(result)

for name,use,result,expected in [
    ('valid',['a','b'],['b','a'],(True,True)),
    ('wrong-id',['a'],['b'],(False,False)),
    ('duplicate-result',['a'],['a','a'],(True,False)),
    ('duplicate-use',['a','a'],['a'],(True,False))]:
    actual=pair(use,result); print(name,*actual); assert actual==expected
```
- Actual stdout:
```text
valid True True
wrong-id False False
duplicate-result True False
duplicate-use True False
```
- This is a constructed counterexample and positive/negative control, not the upstream SDK test suite or native host runtime. No metric or adoption claim.

## NO_DECISION_SECTION
NO_DECISION / NO_HOST_PROMOTION. Source review and standalone control do not authorize host change.

## EVIDENCE_DELTA
- NEW_EVIDENCE: linked issue, duplicate proposal patch comparison, four executed abstract multiplicity controls.
- CORRECTED_INTERPRETATION: tail validity != history validity; set match != multiplicity match.
- UNCHANGED_BOUNDARY: EXTERNAL_RISK != LOCAL_INCIDENT != EXISTING_DEFENSE != MEASURED_EFFECTIVENESS.
- NEW_COUNTEREVIDENCE: duplicate-result and duplicate-use match sets but not counts in explicit toy fixtures.
- UNKNOWN_RETAINED: schema duplicate rejection, actual SDK exposure, upstream acceptance and local applicability.
- NEXT_RETEST_CONDITION: exact accepted SDK, invalid prefix, valid multi-round, duplicate IDs and changed schema; independent runtime and effect receipts.

## NEXT_HANDOFF
Retain same-day pair for eligible closed week; do not manufacture weekly/monthly final.

## BOUNDARY_CHECK
Actual upstream patch review and standalone control executed. Shared git ls-remote attempt failed exit 128 DNS; full checker, SDK, host runtime NOT_EXECUTED. No history or host changes. Human authorization separate from checker result.
