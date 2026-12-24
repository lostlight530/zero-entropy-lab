# A1 — 2026-12-24 / 聚合任务正常返回不等于各任务成功

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2026-12-24
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Source Status: VERIFIED_SOURCE_SCOPE
Current Path Status: REVIEW_CANDIDATE
Source Identity: CPython 3.12 asyncio.gather return_exceptions
Source Authority For Claim: PRIMARY_LANGUAGE_LIBRARY_DOCUMENTATION_FOR_LIBRARY_SEMANTICS_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE

Original source main: `e607f5d49638f065346560538e7e0f4d6c99cbfe`
Delivery base after Daily merge: `3129394235aabe7db465f7fee4bea479bf86b32e`
Actual execution UTC: 2026-12-24T04:27:45.813788+00:00–2026-12-24T04:27:45.820819+00:00 (shared bounded local execution window)
Environment: CPython 3.12.16

## INPUT_RECORD

Dec23 区分 Queue 完成记账与效果，本日向聚合 wait/return 边界扩展；可证伪假设 gather 正常返回且所有 Task.done 能推出每项成功

## EXTERNAL_SOURCE_RECORDS

Source ID: PYTHON-312-ASYNCIO-GATHER
URL: https://docs.python.org/3.12/library/asyncio-task.html#asyncio.gather
Evidence Tier: PRIMARY_API_DOCUMENTATION
External Evidence: PUBLIC_DOC_AND_BOUNDED_LOCAL_CONTROL
Confidence: VERIFIED_FOR_LISTED_FIXTURES_ONLY
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Local Incident Evidence: NOT_ESTABLISHED
Uncertainty: 真实接收方及目标效果未观测
Accessed: 2026-12-24

return_exceptions=True 将异常包含到返回结果，不将它们转换为业务成功

## RAW_RELIABILITY_SIGNAL_LOG

各例两任务；每个任务由布尔输入决定返回字符串 ok 或抛 ValueError；实际输出为类型及 done 状态

| 输入 | 结果类型 | done |
| --- | --- | --- |
| True,True | str,str | True,True |
| True,False | str,ValueError | True,True |
| False,False | ValueError,ValueError | True,True |

```python
import asyncio
async def a(ok):
    if not ok: raise ValueError('fixture')
    return 'ok'
async def main():
    for xs in [(True,True),(True,False),(False,False)]:
        tasks=[asyncio.create_task(a(x)) for x in xs]
        result=await asyncio.gather(*tasks,return_exceptions=True)
        assert all(t.done() for t in tasks) and len([r for r in result if r=='ok'])==sum(xs)
asyncio.run(main())
```

三个实际断言通过，聚合均正常结束，却只有第一组全部成功；本地 ok 仍不是实际业务效果

## NEXT_HANDOFF

同日 A2 须在 A1 合并并读回后执行，区分成员任务异常、明确允许部分成功与权威收据

## BOUNDARY_CHECK

Boundary Violation: NO
无生产行为、权限修改或独立科学复验
