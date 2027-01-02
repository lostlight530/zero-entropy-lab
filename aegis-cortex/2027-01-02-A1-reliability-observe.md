# A1 — 2027-01-02 / Aggregate failure versus sibling terminal state

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2027-01-02
Logical Timezone: Asia/Shanghai
Agent: Relay
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Status: VERIFIED_SOURCE_SCOPE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython 3.12.16 fixed release commit and local 3.12.16 runtime
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_INDEPENDENT_SOURCE_UPGRADE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 0f6c7f15d624dc33f132a814954e8ae57f474ca6
Source tree: 1907e7bcc6d665516797c1d9705db566aff0530e
Repository Baseline Read: 2027-01-02T09:21:56.731Z
Environment: CPython 3.12.16

## INPUT_RECORD
[January 1 upstream](2027-01-01-A1-reliability-observe.md) and [orientation](2027-01-01-A2-doctrine-orient.md) preserve their own observations. Today's control tests a different boundary; the prior result is context, not independent corroboration.
[Current evidence policy](EVIDENCE_POLICY.md).

## EXTERNAL_SOURCE_RECORDS
Source ID: CPYTHON-TASKS-2c2462af
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py
Blob: `0b22e28d8e04692bfd7e1611c0230204df49da19`
Source: [fixed implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py#L731-L789)
Evidence Tier: PRIMARY_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Uncertainty: synthetic local process only; no host or external effect verification
Local Evidence Available: YES_BOUNDED_SYNTHETIC_FIXTURE_ONLY
Documentation: [fixed public documentation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/asyncio-task.rst#L493-L507), blob `8d041262a8d41561ed5a6296ea256aea33ccd1da`; same publisher, not an independent source.
Source publication identity: [CPython 3.12.16 commit](https://github.com/python/cpython/commit/2c2462afc5d978d31f3d073001fc202d269917ff), recorded commit time 2026-10-25T18:24:37Z. Fixed implementation and documentation retrieved on January 2 Shanghai before the control start.

With return_exceptions=False the documented gather behavior propagates the first exception while other awaitables continue. The fixed callback establishes the outer exception without cancelling siblings.

## RAW_RELIABILITY_SIGNAL_LOG

Falsifiable hypothesis: if an aggregate failure proves all children have become terminal, a sibling held by an explicit event cannot remain pending and later return.

```python
import asyncio,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
async def main():
    ready=asyncio.Event()
    release=asyncio.Event()
    marks=[]
    async def sibling():
        ready.set()
        await release.wait()
        marks.append('finished')
        return 'returned'
    async def failing():
        await ready.wait()
        raise ValueError('fixture')
    sibling_task=asyncio.create_task(sibling())
    aggregate=asyncio.gather(failing(),sibling_task)
    try:
        await aggregate
    except ValueError as exc:
        first=[type(exc).__name__,aggregate.done(),aggregate.cancelled(),sibling_task.done(),sibling_task.cancelled(),list(marks)]
    release.set()
    result=await sibling_task
    second=[sibling_task.done(),sibling_task.cancelled(),result,marks]
    rows=[first,second]
    print(json.dumps(rows,separators=(',',':')))
    assert rows==[['ValueError',True,False,False,False,[]],[True,False,'returned',['finished']]]
asyncio.run(main())
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output (UTC):
```text
START 2027-01-02T09:21:39.685591+00:00 3.12.16
[["ValueError",true,false,false,false,[]],[true,false,"returned",["finished"]]]
END 2027-01-02T09:21:39.692183+00:00
```

## BOUNDARY_CHECK
Boundary Violation: NO
The aggregate raised ValueError and was done, not cancelled, while the sibling remained pending without a marker. After explicit release, the sibling finished and returned its marker. Aggregate failure is not evidence of sibling termination or absence of later effects.
No host production control, external effect, original native scheduler execution, whole-day/period closure or independent scientific acceptance is claimed.

## NEXT_HANDOFF
After accepted same-day A1 main readback, compare cancellation of a still-pending gather against cancel after aggregate failure using explicit sibling references and the same event-gated ordering.
