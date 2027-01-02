# A2 — 2027-01-02 / Cancellation before aggregate completion versus after failure

## CORTEX_RUN_HEADER
Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2027-01-02
Logical Timezone: Asia/Shanghai
Agent: Relay
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Identity: accepted same-day upstream observation and CPython 3.12.16 fixed release commit
Source Authority For Claim: fixed implementation and direct local bounded behavior only
Evidence Class: DOCUMENTED_IMPLEMENTATION_AND_BOUNDED_SYNTHETIC_FIXTURE
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_NEW_CONTROL_NO_INDEPENDENT_SOURCE_UPGRADE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 4b87df4ac6644a8709a067fc363da17198614457
Source tree: b09ca11fc1b7e43953af36583d2fd3543a582d01

## INPUT_RECORD
Input: [2027-01-02-A1-reliability-observe.md](2027-01-02-A1-reliability-observe.md)
[Accepted original #1224](https://github.com/lostlight530/zero-entropy-lab/pull/1224); head `249c65b3bf2969a2ed36789aa7d81d4bcbee038a`, merged and read-back main `4b87df4ac6644a8709a067fc363da17198614457`, accepted record blob `73a0e9ae6ddbd43c8570115455938fbb38e90044`, actual readback 2027-01-02T09:25:13.154Z. This separate downstream control was executed after accepted upstream readback.

## RISK_CLASSIFICATION
External Risk: NOT_ESTABLISHED
Local Evidence: bounded synthetic event-loop control only

## ORIENTATION_NOTES

A1 established that a failed aggregate may finish before its sibling. Compare calling aggregate.cancel() while the aggregate is still pending with calling it only after an exception has propagated. The worker is held by an explicit event in both cases; maintain the worker handle through observation and cleanup.

Source: [fixed gathering-future cancel](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py#L702-L728) and [fixed documentation on post-completion cancellation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/asyncio-task.rst#L557-L567); fixed CPython implementation blob `0b22e28d8e04692bfd7e1611c0230204df49da19`; read again after upstream acceptance, inherited source lineage, no independent corroboration.

```python
import asyncio,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
async def control(after_failure):
    ready=asyncio.Event()
    release=asyncio.Event()
    marks=[]
    async def sibling():
        ready.set()
        try:
            await release.wait()
        except asyncio.CancelledError:
            marks.append('cancelled')
            raise
        marks.append('finished')
        return 'returned'
    async def companion():
        await ready.wait()
        if after_failure:
            raise ValueError('fixture')
        await release.wait()
    worker=asyncio.create_task(sibling())
    other=asyncio.create_task(companion())
    aggregate=asyncio.gather(worker,other)
    await ready.wait()
    if after_failure:
        try:
            await aggregate
        except ValueError:
            pass
    before=[aggregate.done(),worker.done()]
    requested=aggregate.cancel()
    if not after_failure:
        try:
            await aggregate
        except asyncio.CancelledError:
            pass
    else:
        release.set()
    try:
        result=await worker
    except asyncio.CancelledError:
        result='CancelledError'
    await asyncio.gather(other,return_exceptions=True)
    return [after_failure,before,requested,aggregate.done(),worker.done(),worker.cancelled(),result,marks]
async def main():
    rows=[await control(False),await control(True)]
    print(json.dumps(rows,separators=(',',':')))
    assert rows==[[False,[False,False],True,True,True,True,'CancelledError',['cancelled']],[True,[True,False],False,True,True,False,'returned',['finished']]]
asyncio.run(main())
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output (UTC):
```text
START 2027-01-02T09:25:14.342513+00:00 3.12.16
[[false,[false,false],true,true,true,true,"CancelledError",["cancelled"]],[true,[true,false],false,true,true,false,"returned",["finished"]]]
END 2027-01-02T09:25:14.344048+00:00
```

## NO_DECISION_SECTION
Pending aggregate cancellation returned true and the worker observed cancellation before terminal CancelledError. After a raised sibling exception, the aggregate was already done while its remaining worker was pending; cancel returned false, and explicit release allowed that worker to finish normally. Thus aggregate failure and aggregate cancellation request state cannot establish child termination. Local Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST. Remaining Uncertainty: real external effect, authorization, distributed recovery and retry safety not established.

## NEXT_HANDOFF
Before retry or recovery, distinguish the aggregate's completion state, each child identity and actual terminal/effect receipts. No host modification or policy decision is proposed.

## BOUNDARY_CHECK
Boundary Violation: NO
Actual bounded local control only. No native scheduler execution, host production, external side effects, whole-day/period closure or independent scientific acceptance.
