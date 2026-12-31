# A2 — 2027-01-01 / Deadline wrapper and shielded worker terminal divergence

## CORTEX_RUN_HEADER
Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2027-01-01
Logical Timezone: Asia/Shanghai
Agent: Relay
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Identity: accepted same-day upstream observation and CPython 3.12.16
Source Authority For Claim: fixed implementation and direct local bounded behavior only
Evidence Class: DOCUMENTED_IMPLEMENTATION_AND_BOUNDED_SYNTHETIC_FIXTURE
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_NEW_CONTROL_NO_INDEPENDENT_SOURCE_UPGRADE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 5ee24ec40d632b96e3eebe433f7b17fe3cb5d761
Source tree: 7738a53cc1576d75d0ea048af19a7b8e3222f410

## INPUT_RECORD
Input: [2027-01-01-A1-reliability-observe.md](2027-01-01-A1-reliability-observe.md)
[Accepted original #1206](https://github.com/lostlight530/zero-entropy-lab/pull/1206); exact head `4fae991ec4ecf595c3afff6fe44f7dbe6df8a41a`, merge and readback main `5ee24ec40d632b96e3eebe433f7b17fe3cb5d761`, accepted record blob `6dbf375b2c8dd2a493aee1c5debd2c7454cffb27`, actual readback 2026-12-31T16:24:03.062Z. The downstream control was executed after this readback

## RISK_CLASSIFICATION
External Risk: NOT_ESTABLISHED
Local Evidence: bounded local CPython event-loop control

## ORIENTATION_NOTES

A1 observed a pending task surviving asyncio.wait timeout. Compare wait_for deadline handling for an event-gated worker with and without the shield wrapper; both caller deadlines are explicit zero-timeout controls; the worker is known to be blocked at an Event

Source: [fixed CPython wait_for](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py#L472-L519) and [shield implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py#L865-L922); source blob `0b22e28d8e04692bfd7e1611c0230204df49da19`, read again after upstream acceptance; inherited same publisher and implementation, not independent corroboration

```python
import asyncio,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
async def control(shielded):
    ready=asyncio.Event()
    release=asyncio.Event()
    marks=[]
    async def worker():
        ready.set()
        try:
            await release.wait()
        except asyncio.CancelledError:
            marks.append('cancelled')
            raise
        marks.append('finished')
        return 'returned'
    task=asyncio.create_task(worker())
    await ready.wait()
    try:
        await asyncio.wait_for(asyncio.shield(task) if shielded else task,timeout=0)
    except TimeoutError:
        timeout=True
    else:
        timeout=False
    before=[task.done(),task.cancelled(),list(marks)]
    release.set()
    try:
        result=await task
    except asyncio.CancelledError:
        result='CancelledError'
    return [shielded,timeout,before,task.done(),task.cancelled(),result,marks]
async def main():
    rows=[await control(False),await control(True)]
    print(json.dumps(rows,separators=(',',':')))
    assert rows==[[False,True,[True,True,['cancelled']],True,True,'CancelledError',['cancelled']],[True,True,[False,False,[]],True,False,'returned',['finished']]]
asyncio.run(main())
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output
```text
START 2026-12-31T16:24:22.274624+00:00 3.12.16
[[false,true,[true,true,["cancelled"]],true,true,"CancelledError",["cancelled"]],[true,true,[false,false,[]],true,false,"returned",["finished"]]]
END 2026-12-31T16:24:22.278177+00:00
```

## NO_DECISION_SECTION
Both wait_for callers timed out. The direct task was cancelled and its local marker recorded cancellation; the shielded worker was still pending after caller timeout and returned after explicit release. A caller timeout alone cannot establish a cancelled underlying task, its terminal state or the absence of later action

Local Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST. Remaining Uncertainty: actual external effects, authorization, distributed cancellation and retry outcomes remain unverified. No recommendation to apply shield to a host task; no host change, independent experiment or external adoption

## NEXT_HANDOFF
Retain the observer/wrapper and worker identities separately, then correlate actual target/effect receipts before evaluating whether an underlying action is complete or safe to retry

## BOUNDARY_CHECK
Boundary Violation: NO
Actual local CPython control only. No external effect, authority, host production, scheduler execution, whole-day/period closure or independent scientific acceptance
