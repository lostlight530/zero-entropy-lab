# A1 — 2027-01-01 / Wait timeout and pending-task continuation

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2027-01-01
Logical Timezone: Asia/Shanghai
Agent: Relay
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Status: VERIFIED_SOURCE_SCOPE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython fixed source and local 3.12.16 runtime
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 4e19c02396146bea56e9c1e8aede9b563b782daf
Source tree: 24a44a0b593b553066dcc64e5a05b4423bc34507
Environment: CPython 3.12.16

## INPUT_RECORD
[December 31 A1](2026-12-31-A1-reliability-observe.md) and [A2](2026-12-31-A2-doctrine-orient.md) concern cancellation requests and terminal state; this is a different wait-timeout observation with an event-controlled worker
[Current evidence policy](EVIDENCE_POLICY.md)

## EXTERNAL_SOURCE_RECORDS
Source ID: CPYTHON-TASKS-2c2462af
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py
Blob: `0b22e28d8e04692bfd7e1611c0230204df49da19`
Evidence Tier: PRIMARY_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Uncertainty: local event-loop control only; no external cancellation or effect authority
Documentation: [fixed asyncio task documentation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/asyncio-task.rst) Blob `8d041262a8d41561ed5a6296ea256aea33ccd1da`, same publisher, actual source read January 1 Shanghai

The fixed wait implementation returns separate done/pending sets. The official documentation distinguishes its timeout from cancellation of the waited task

## RAW_RELIABILITY_SIGNAL_LOG

Falsifiable hypothesis: if wait timeout necessarily cancels an underlying task or proves no later action, a task returned as pending after the zero-timeout observation cannot resume and produce its marker. Event gates hold and release the worker under an explicit order

```python
import asyncio,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
async def main():
    ready=asyncio.Event()
    release=asyncio.Event()
    marks=[]
    async def worker():
        ready.set()
        await release.wait()
        marks.append('finished')
        return 'returned'
    task=asyncio.create_task(worker())
    await ready.wait()
    done,pending=await asyncio.wait({task},timeout=0)
    first=[len(done),task in pending,task.done(),task.cancelled(),list(marks)]
    release.set()
    result=await task
    done2,pending2=await asyncio.wait({task},timeout=0)
    second=[task in done2,len(pending2),task.done(),task.cancelled(),result,marks]
    rows=[first,second]
    print(json.dumps(rows,separators=(',',':')))
    assert rows==[[0,True,False,False,[]],[True,0,True,False,'returned',['finished']]]
asyncio.run(main())
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output (UTC)
```text
START 2026-12-31T16:22:24.684636+00:00 3.12.16
[[0,true,false,false,[]],[true,0,true,false,"returned",["finished"]]]
END 2026-12-31T16:22:24.687100+00:00
```

## BOUNDARY_CHECK
Boundary Violation: NO
Wait returned zero done tasks and one pending task, with task.done and task.cancelled false. After explicitly releasing the worker, its local marker finished and return value appeared. The wait timeout and worker terminal state are distinct
External risk or a local incident, real effects, authorization, retry safety, native scheduler run and independent scientific acceptance remain unestablished

## NEXT_HANDOFF
After accepted same-day A1 main readback, compare wait_for deadline behavior with and without shield against the same event-gated underlying worker, retaining actual post-timeout task status and marker evidence
