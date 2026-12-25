# A1 — 2026-12-25 / FIRST_EXCEPTION 返回不代表其他任务已取消

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2026-12-25
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Source Status: VERIFIED_SOURCE_SCOPE
Current Path Status: REVIEW_CANDIDATE
Source Identity: CPython 3.12 asyncio.wait FIRST_EXCEPTION
Source Authority For Claim: PRIMARY_LANGUAGE_LIBRARY_DOCUMENTATION_FOR_LIBRARY_SEMANTICS_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE

Original source main: `e545b5512f398b3d32d48891895db63c54509b1c`
Actual execution UTC: 2026-12-25T02:45:29.740037Z–02:45:29.750354Z (shared bounded local fixture window)
Environment: CPython 3.12.16

## INPUT_RECORD

Dec24 区分 gather 的正常聚合返回与单任务结果；本日研究另一机制 FIRST_EXCEPTION 早期返回是否能当作其他任务已结算或取消的证明

## EXTERNAL_SOURCE_RECORDS

Source ID: PYTHON-312-ASYNCIO-WAIT
URL: https://docs.python.org/3.12/library/asyncio-task.html#asyncio.wait
Evidence Tier: PRIMARY_API_DOCUMENTATION
External Evidence: PUBLIC_DOC_AND_BOUNDED_LOCAL_CONTROL
Confidence: VERIFIED_FOR_LISTED_FIXTURES_ONLY
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Local Incident Evidence: NOT_ESTABLISHED
Uncertainty: 外部执行、权限及业务效果未验证
Accessed: 2026-12-25

FIRST_EXCEPTION 在某 Future 以异常完成时返回；无异常时等价于 ALL_COMPLETED，不表示所有待定任务都被取消

## RAW_RELIABILITY_SIGNAL_LOG

```python
import asyncio
async def main():
    for mode in ['fail','ok']:
        gate=asyncio.Event()
        async def a():
            if mode=='fail': raise ValueError('fixture')
            return 'ok'
        async def b():
            await gate.wait(); return 'late'
        t1,t2=asyncio.create_task(a()),asyncio.create_task(b())
        if mode=='ok': gate.set()
        done,pending=await asyncio.wait([t1,t2],return_when=asyncio.FIRST_EXCEPTION)
        before=(len(done),len(pending),t2.cancelled())
        gate.set(); outcome=await asyncio.gather(t1,t2,return_exceptions=True)
        print(mode,before,[type(x).__name__ for x in outcome])
        assert before==((1,1,False) if mode=='fail' else (2,0,False))
asyncio.run(main())
```

| 夹具 | 返回时 done/pending | t2.cancelled | 结算后的结果 |
| --- | --- | --- | --- |
| fail | 1/1 | false | ValueError,str |
| ok | 2/0 | false | str,str |

两项实际断言退出0；返回时仍有待定成员，不主动清理会继续执行。此处 gate 控制无外部效果；后续收尾已实际完成

## NEXT_HANDOFF

同日 A2 在 A1 合并及精确读回后，构造区分待定任务、成员终态、撤销和真实效果的条件判断

## BOUNDARY_CHECK

Boundary Violation: NO
未测试宿主真实网络、生产效果、授权变化或第三方独立科研复验
