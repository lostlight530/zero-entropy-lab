# A2 — 2026-12-31 / Cancellation after terminal completion

## CORTEX_RUN_HEADER
Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2026-12-31
Logical Timezone: Asia/Shanghai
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
Source main: 2fdaa6f2e512fdc5b718659951b42a7adf367257
Source tree: f24a5889fbe0b89c2ec534b03b5f5cd3c1c72b65

## INPUT_RECORD
Input: [2026-12-31-A1-reliability-observe.md](2026-12-31-A1-reliability-observe.md)
[Accepted original #1189](https://github.com/lostlight530/zero-entropy-lab/pull/1189); exact head `5e999672a4a04267b604454f18c68fd4949e9747`, merge and readback main `2fdaa6f2e512fdc5b718659951b42a7adf367257`, accepted record blob `b3359910e24525472af5a101b0af4a0b794cb09b`, actual readback 2026-12-30T16:24:48.765Z. Downstream control executed only after readback

## RISK_CLASSIFICATION
External Risk: NOT_ESTABLISHED

## ORIENTATION_NOTES
The previous cancellation request returned true but the coroutine caught cancellation and returned. The complementary control issues a request after completion.

Source: [fixed CPython implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py); inherited same publisher and implementation, not independent source or third-party evaluation

```python
import asyncio,sys,json
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
async def main():
 marks=[]
 async def worker():marks.append('finished');return 'returned'
 t=asyncio.create_task(worker()); result=await t
 req=t.cancel(); rows=[req,t.cancelled(),t.done(),result,marks]
 print(json.dumps(rows));assert rows==[False,False,True,'returned',['finished']]
asyncio.run(main())
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output
```text
START 2026-12-30T16:25:01.497459+00:00 3.12.16
[false, false, true, "returned", ["finished"]]
END 2026-12-30T16:25:01.498631+00:00
```

## NO_DECISION_SECTION
A cancellation request after completion returns false and the completed marker persists. Local Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST. Remaining Uncertainty: external effect and recovery semantics are not established.
No host change or real production recommendation, independent experiment or external adoption

## NEXT_HANDOFF
Require actual effect identity and independent state or receipt authority before making a cross-boundary claim

## BOUNDARY_CHECK
Boundary Violation: NO
Local CPython control only. No production task, external effect, authority or scientific acceptance established
