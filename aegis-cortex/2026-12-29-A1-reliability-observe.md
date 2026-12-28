# A1 — 2026-12-29 / 等待超时与取消抑制后的终态分别判定

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2026-12-29
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Source Status: VERIFIED_SOURCE_SCOPE
Current Path Status: REVIEW_CANDIDATE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython v3.12.16 immutable source commit 2c2462afc5d978d31f3d073001fc202d269917ff
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 20bf892df2109ecf5f250df7213e0eaad9838f03
Actual execution UTC: 2026-12-28T16:17:23.554229+00:00–2026-12-28T16:17:23.555617+00:00
Environment: CPython 3.12.16

## INPUT_RECORD

12/28 的单 Future 终态写保护之后，本次研究已进入等待的任务响应取消时与调用者等待终态的关系；今日的局部研究不重复此前原生记录，实际执行日期仅限本时点

- [前一日 observation](https://github.com/lostlight530/zero-entropy-lab/blob/20bf892df2109ecf5f250df7213e0eaad9838f03/aegis-cortex/2026-12-28-A1-reliability-observe.md)
- [现行证据合同](https://github.com/lostlight530/zero-entropy-lab/blob/20bf892df2109ecf5f250df7213e0eaad9838f03/aegis-cortex/EVIDENCE_POLICY.md)；固定主干树 `79d31802113bf3592eca2e733353ee42e3791284`
- 当前替代执行、NEXUS 自动化和独立维护 A1/A2 各自建账，不等同于宿主生产或全天完成

## EXTERNAL_SOURCE_RECORDS

Source ID: CPYTHON-31216-WAIT-FOR-CANCELLATION
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py
Evidence Tier: PRIMARY_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Uncertainty: host runtime, real authorization, external effect acceptance and independent replication not assessed

Lib/asyncio/tasks.py 的 Git blob 为 `0b22e28d8e04692bfd7e1611c0230204df49da19`，37362 bytes；固定 Git Tree 与实际取得字节重算一致；固定 CPython `wait_for` 的非正数预算路径在未完成任务上先请求取消并等待，之后读取任务结果；源码亦区分取消抑制后返回的值与 CancelledError 转换为 TimeoutError；不是实际超时服务、更不是对外部效果的撤销证明

## RAW_RELIABILITY_SIGNAL_LOG

可证伪假设：如果零预算 wait_for 一定返回 TimeoutError，那么在已经启动的工作对象中捕获取消并正常返回不可能改变调用者结果；实际在本地执行，可由以下完整控制及其结果检验；没有真实业务输入或远端调用

| control | caller outcome | worker.done | worker.cancelled | local markers |
| --- | --- | --- | --- | --- |
| propagate cancellation | TimeoutError | true | true | cancel-seen |
| suppress cancellation | substitute | true | false | cancel-seen; local-mark |

```python
import asyncio, sys, json
from datetime import datetime, timezone
async def test(suppress):
    started=asyncio.Event()
    gate=asyncio.Event()
    events=[]
    async def worker():
        started.set()
        try: await gate.wait()
        except asyncio.CancelledError:
            events.append("cancel-seen")
            if suppress:
                events.append("local-mark")
                return "substitute"
            raise
    t=asyncio.create_task(worker())
    await started.wait()
    try: outcome=await asyncio.wait_for(t,0)
    except TimeoutError: outcome="TimeoutError"
    return [suppress,outcome,t.done(),t.cancelled(),events]
async def main():
    p=await test(False); s=await test(True)
    assert p==[False,"TimeoutError",True,True,["cancel-seen"]]
    assert s==[True,"substitute",True,False,["cancel-seen","local-mark"]]
    print(json.dumps([p,s]))
print("START",datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
asyncio.run(main())
print("END",datetime.now(timezone.utc).isoformat())
```

实际原始输出：

```text
START 2026-12-28T16:17:23.554229+00:00 3.12.16
[[false, "TimeoutError", true, true, ["cancel-seen"]], [true, "substitute", true, false, ["cancel-seen", "local-mark"]]]
END 2026-12-28T16:17:23.555617+00:00
```

进程退出 0；观察只支持 CPython 3.12.16 本控制；未执行宿主 runtime、网络、真实权限、实际目标效果或独立科学复现

## NEXT_HANDOFF

A2 仅在本日 A1 正式接受并回读精确 blob 后执行；建议构造在取消前后已产生本地 effect 标记的有界病例，区分取消传播、调用者结果与接收回执；禁止真实外部重试

## BOUNDARY_CHECK

Boundary Violation: NO
本地合成控制不替代生产自动化，不建立真实权限、实际效果、宿主采用或外部独立证据
