# A2 Daily Doctrine Orient — 2026-11-30 / transaction-scoped selection and copy

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A2
Canonical Identity: zero/aegis/A2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-11-30
Logical Timezone: Asia/Shanghai
Agent: GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 294d073ef2eb973b5a0e3ea577bd5d120113e04a
Run Identity: zero/aegis/A2/2026-11-30/294d073e/transaction-selection
Evidence Class: EXTERNAL_RISK_CLASS
Source Identity: openai/openai-agents-python PR 6259 / bb468f057b885fe0497f91828ba12c60618a35a9
Source Authority For Claim: PRIMARY_PROPOSED_PATCH_AND_AUTHOR_FIXTURE
Independent Verification: MERGED_INPUT_READBACK / SOURCE_DIFF_REVIEW / STANDALONE_SQLITE_EXECUTED / SDK_NOT_EXECUTED
Local Incident Evidence: NOT_ESTABLISHED
Local Repository Evidence: NOT_OBSERVED
Existing Defense: UNKNOWN
Measured Effectiveness: NOT_COMPUTED
Host Applicability: UNKNOWN
Evidence Upgrade Basis: BOUNDED_STANDALONE_SQLITE_CONTROL / NO_RELEASE_PROMOTION
Original Execution Status: SOURCE_REVIEW_AND_STANDALONE_CONTROL_EXECUTED / FULL_CHECKER_NOT_EXECUTED
Current Path Status: PROPOSED_DRAFT_PR / NOT_MERGED_AT_AUTHORING
Task Status: BOUNDED_SOURCE_ORIENTATION / NO_HOST_DECISION
Write Scope: aegis-cortex/2026-11-30-A2-doctrine-orient.md
Host Kernel Modification: NO
Boundary Violation: NO

## INPUT_RECORD
- Original Native A1 PR #968 merged 294d073ef2eb973b5a0e3ea577bd5d120113e04a at 2026-11-30T00:53:13Z. Fresh main exact aegis-cortex/2026-11-30-A1-reliability-observe.md @ c8fb6adb3f180563c49e85fc5b8f9c76ca2377f6 read in full. Original author-time delivery state preserved.
- Policy 4977de3ac6cc8fbfd59bb0f7ebbb1957a9f22d84 and checker f557f7ff32687dd8e169dea032a6e11c64804c68 read. Initial open PR query empty; exact tree shows A2 absent. W48 closed, November month OPEN.

## RISK_CLASSIFICATION
- External Risk: https://github.com/openai/openai-agents-python/pull/6259 remains OPEN / UNMERGED at exact A1 head. Rechecked both source/test diff surfaces. Resolver is passed into copy transaction, resolves against captured source branch after write reservation, and selects first matching user turn. Author tests exercise switch/replacement, failed name reuse and successful retry.
- The proposed copy commits separately from generation-guarded pointer update; the PR describes cancellation ambiguity. Transaction-scoped matching does not prove caller receipt or whole-operation atomicity. Same upstream proposal is one source lineage.
- Local Evidence: no Zero incident receipt or exact installed dependency established. Local Applicability: UNKNOWN. Existing Defense UNKNOWN; Measured Effectiveness NOT_COMPUTED.
- Remaining Uncertainty: acceptance, cancellation, branch-pointer durability, authorization, actual Zero exposure.

## ORIENTATION_NOTES
- Actual standalone file-backed SQLite control, Python 3.13.5 / SQLite 3.46.1, 2026-11-30T01:30:36Z–01:30:37Z shared batch. Command python /tmp/native1130/a2.py; exit 0; no stderr observed. UTF-8 LF script SHA256 b9268a7c5695973980cdb9a81ffd2082e39328bf89ae34381c7bb8a8486c5598.
```python
import sqlite3,tempfile,pathlib
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d)/'state.db'; a=sqlite3.connect(p); b=sqlite3.connect(p,timeout=0)
    a.execute('create table turns(branch text,n int,body text,primary key(branch,n))'); a.executemany('insert into turns values(?,?,?)',[('main',1,'prefix'),('main',2,'match'),('other',2,'different')]); a.commit()
    n=a.execute("select n from turns where branch='main' and body='match'").fetchone()[0]
    print('switched',a.execute("select body from turns where branch='other' and n=?",(n,)).fetchone()[0]); assert n==2
    b.execute("update turns set body='replacement' where branch='main' and n=2"); b.commit()
    body=a.execute("select body from turns where branch='main' and n=?",(n,)).fetchone()[0]; print('replaced',body); assert body=='replacement'
    a.execute('begin immediate'); assert a.execute("select n from turns where branch='main' and body='match'").fetchone() is None
    try: b.execute("update turns set body='match' where branch='main' and n=2"); raise AssertionError('unexpected write')
    except sqlite3.OperationalError as e: print('competing_writer',str(e)); assert 'locked' in str(e); b.rollback()
    a.rollback(); b.execute("update turns set body='match' where branch='main' and n=2"); b.commit()
    a.execute('begin immediate'); n=a.execute("select n from turns where branch='main' and body='match'").fetchone()[0]; rows=a.execute("select body from turns where branch='main' and n<?",(n,)).fetchall(); a.commit(); print('retry_prefix',rows); assert rows==[('prefix',)]
    a.close(); b.close()
```
Actual stdout:
```text
switched different
replaced replacement
competing_writer database is locked
retry_prefix [('prefix',)]
```
- Two connections to a disposable scratch database. Ordered switch/replacement controls, actual lock rejection with timeout zero, and successful matching-prefix read after retry. The fixture reads a prefix; it does not create a durable SDK branch or implement pointer switching/cancellation. No concurrency rate or defense effectiveness measured. Temporary store deleted at exit.

## NO_DECISION_SECTION
NO_DECISION / NO_HOST_PROMOTION. Selection and consumption must share a verified revision or bounded transaction where required; no universal repair or local doctrine change inferred.

## EVIDENCE_DELTA
- NEW_EVIDENCE: exact proposed source/test reread and actual scratch SQLite control.
- CORRECTED_INTERPRETATION: matching ordinal can outlive matching content; lock scope is not completion scope.
- UNCHANGED_BOUNDARY: EXTERNAL_RISK != LOCAL_INCIDENT != EXISTING_DEFENSE != MEASURED_EFFECTIVENESS.
- NEW_COUNTEREVIDENCE: replaced/switch content, competing writer rejection, and valid retry read in scoped fixture.
- UNKNOWN_RETAINED: actual SDK behavior, cancellation and pointer recovery, Zero applicability.
- NEXT_RETEST_CONDITION: pinned SDK; exact source branch/revision, failed-name reuse, committed copy and pointer identities, cancel-before/after-commit and independent readback.

## NEXT_HANDOFF
Retain same-day native pair in W49, not W48; November FINAL not due. Independent maintenance A2 is separate.

## BOUNDARY_CHECK
Source review and standalone SQLite executed. Full checker, upstream SDK and Zero runtime NOT_EXECUTED. No host, Ballast or historical edits. Human Maintainer authorization separate from validation.
