# A1 — 2026-12-31 / Cancellation request and cancellation terminal divergence

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2026-12-31
Logical Timezone: Asia/Shanghai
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
Source main: b979f4f0a357df2a14643c5e3291b603f2b5d2de
Source tree: 00d1b73134f0455c1ae76d16ba7db1c7f8e8f509
Environment: CPython 3.12.16

## INPUT_RECORD
[Predecessor](2026-12-30-A1-reliability-observe.md) preserves its own December 30 observation; this is a new bounded control on a different condition
[Current evidence contract](EVIDENCE_POLICY.md)

## EXTERNAL_SOURCE_RECORDS
Source ID: CPYTHON-TASKS-2c2462af
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py
Uncertainty: bounded single local interpreter control; not a remote cancellation or authority receipt
Source: [CPython fixed implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py)
Blob: `0b22e28d8e04692bfd7e1611c0230204df49da19`
Evidence Tier: PRIMARY_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY

The fixed Task.cancel implementation describes a cancellation request rather than a guarantee of a cancelled terminal; a coroutine may handle the injected cancellation

## RAW_RELIABILITY_SIGNAL_LOG

Falsifiable expectation: If a successful cancel request proves a cancelled terminal with no subsequent action, the worker cannot catch cancellation, return and append the marker

```python
import asyncio,sys,json
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
async def main():
 ready=asyncio.Event(); marks=[]
 async def worker():
  ready.set()
  try: await asyncio.Event().wait()
  except asyncio.CancelledError: marks.append('caught'); return 'returned'
 task=asyncio.create_task(worker());await ready.wait()
 req=task.cancel(); result=await task
 rows=[req,task.cancelled(),task.done(),result,marks]
 print(json.dumps(rows));assert rows==[True,False,True,'returned',['caught']]
asyncio.run(main())
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output (UTC):
```text
START 2026-12-30T16:22:21.776212+00:00 3.12.16
[true, false, true, "returned", ["caught"]]
END 2026-12-30T16:22:21.778140+00:00
```

## BOUNDARY_CHECK
Boundary Violation: NO
取消请求、实际任务终态与内存标记分离，不证明外部效果、授权或重试安全
No host production, external effect, independent scientific acceptance, or native scheduler run is claimed

## NEXT_HANDOFF
Second-stage orientation only after accepted main readback; compare the actual cancel response after a task has already reached completed state
