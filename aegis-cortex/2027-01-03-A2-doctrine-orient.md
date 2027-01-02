# A2 — 2027-01-03 / Cancellation count and terminal state diverge

## CORTEX_RUN_HEADER
Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2027-01-03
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
Source main: 2f806b88f09196309fcf89aae558f02fd36acb6b
Source tree: 1fbbf4544447af79dda64d8c40ccf9f5dd7a0b00

## INPUT_RECORD
Input: [2027-01-03-A1-reliability-observe.md](2027-01-03-A1-reliability-observe.md), accepted PR #1227 head cb6252e018d49b5d4baf549c3878eae0a7b4cd73 merge 2f806b88f09196309fcf89aae558f02fd36acb6b blob 6bc7d1d15e909acc94b3fa0945e8f36d5ec05442. Actual accepted-readback occurred before execution.

## RISK_CLASSIFICATION
External Risk: NOT_ESTABLISHED
Local Evidence: bounded synthetic event-loop control only

## ORIENTATION_NOTES
A cancel request is not the terminal state. Compare explicit uncancel against retained request count after suppression; suppression is discouraged and this fixture only separates observables. [Fixed CPython documentation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/asyncio-task.rst#L1269-L1284), same source lineage, no independent corroboration.

```python
import asyncio,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
async def control(clear):
 ready=asyncio.Event()
 release=asyncio.Event()
 async def work():
  ready.set()
  try: await release.wait()
  except asyncio.CancelledError:
   before=asyncio.current_task().cancelling()
   if clear: asyncio.current_task().uncancel()
   return [before,asyncio.current_task().cancelling()]
 t=asyncio.create_task(work())
 await ready.wait()
 requested=t.cancel()
 result=await t
 return [clear,requested,result,t.cancelling(),t.done(),t.cancelled()]
async def main():
 rows=[await control(False),await control(True)]
 print(json.dumps(rows))
 assert rows==[[False,True,[1,1],1,True,False],[True,True,[1,0],0,True,False]]
asyncio.run(main())
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0, UTC output:
```text
START 2027-01-02T16:06:55.275409+00:00 3.12.16
[[false, true, [1, 1], 1, true, false], [true, true, [1, 0], 0, true, false]]
END 2027-01-02T16:06:55.277580+00:00
```

## NO_DECISION_SECTION
Both tasks return normally, but the cancellation count remains one in the no-clear case and zero when explicitly cleared. Count is not terminal status; external effects or authority untested.

Local Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Remaining Uncertainty: real external effect, authorization, distributed recovery and retry safety not established.

## NEXT_HANDOFF
Record child identity, current request count and terminal state independently.

## BOUNDARY_CHECK
Boundary Violation: NO
Research only; no scheduler, production or independent scientific acceptance.
