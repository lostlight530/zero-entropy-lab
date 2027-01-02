# A1 — 2027-01-03 / Cancellation request versus terminal cancellation

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2027-01-03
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
Source main: e0bc43a75fb29cc8c79cf001e8433fd3a72c6f38
Repository Baseline Read: 2027-01-02T16:02Z (fixed main acquisition began around this minute)
Environment: CPython 3.12.16

## INPUT_RECORD
[Prior-day observation](2027-01-02-A1-reliability-observe.md) and [policy](EVIDENCE_POLICY.md), prior evidence not independent corroboration.

## EXTERNAL_SOURCE_RECORDS
Source ID: CPYTHON-3.12.16-2c2462af
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/asyncio-task.rst#L1269-L1284
Evidence Tier: PRIMARY_DOCUMENTATION_OR_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Uncertainty: synthetic process only
Local Evidence Available: YES_BOUNDED_SYNTHETIC_FIXTURE_ONLY
Source retrieved on January 3 Shanghai before execution.

Task.cancel requests interruption; a coroutine may catch the exception and deliberately recover, unlike one that rethrows. The callback request return is not the terminal cancellation state. Suppression is discouraged and this local fixture is not an implementation recommendation.

## RAW_RELIABILITY_SIGNAL_LOG

Falsifiable hypothesis: a successful cancel request necessarily proves terminal cancellation.

```python
import asyncio,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
async def control(suppress):
 ready=asyncio.Event()
 release=asyncio.Event()
 marks=[]
 async def work():
  ready.set()
  try: await release.wait()
  except asyncio.CancelledError:
   marks.append('caught')
   if not suppress: raise
   asyncio.current_task().uncancel()
   return 'recovered'
 t=asyncio.create_task(work())
 await ready.wait()
 accepted=t.cancel()
 before=[accepted,t.done(),t.cancelled()]
 try: result=await t
 except asyncio.CancelledError: result='CancelledError'
 return [suppress,before,t.done(),t.cancelled(),result,marks]
async def main():
 rows=[await control(False),await control(True)]
 print(json.dumps(rows))
 assert rows==[[False,[True,False,False],True,True,'CancelledError',['caught']],[True,[True,False,False],True,False,'recovered',['caught']]]
asyncio.run(main())
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0, original stdout UTC:
```text
START 2027-01-02T16:03:35.414354+00:00 3.12.16
[[false, [true, false, false], true, true, "CancelledError", ["caught"]], [true, [true, false, false], true, false, "recovered", ["caught"]]]
END 2027-01-02T16:03:35.415908+00:00
```

## BOUNDARY_CHECK
Boundary Violation: NO
Task.cancel requests interruption; a coroutine may catch the exception and deliberately recover, unlike one that rethrows. The callback request return is not the terminal cancellation state. Suppression is discouraged and this local fixture is not an implementation recommendation. Fixture-level observation only; no external effect, host capability, independent verification, native schedule execution or natural-period closure.

## NEXT_HANDOFF
After accepted same-day main readback, independently test the distinction between cancellation count and terminal outcome.
