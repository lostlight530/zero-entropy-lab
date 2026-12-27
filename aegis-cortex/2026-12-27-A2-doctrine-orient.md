# A2 — 2026-12-27 / 终态可见与回调完成的分离

## CORTEX_RUN_HEADER
Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2026-12-27
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Evidence Class: DOCUMENTED_IMPLEMENTATION_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython v3.12.16 fixed source and same-day A1 observation
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_AND_LOCAL_FIXTURE_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Local Incident Evidence: NOT_ESTABLISHED
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NONE_SAME_SOURCE_LINEAGE
Source main: 3eafd62c765fd1a5d2d527dc556e7cef2e07f032
Actual execution UTC: 2026-12-27T12:01:48.291178+00:00–2026-12-27T12:01:48.291659+00:00
Environment: CPython 3.12.16

## INPUT_RECORD

同日 A1 [#1157](https://github.com/lostlight530/zero-entropy-lab/pull/1157) 已合并，固定 [2026-12-27-A1-reliability-observe.md](https://github.com/lostlight530/zero-entropy-lab/blob/3eafd62c765fd1a5d2d527dc556e7cef2e07f032/aegis-cortex/2026-12-27-A1-reliability-observe.md) 的 blob eff3170424c04b5af55d7149d3bc5173186efd61 于 2026-12-27T12:01:26.859Z 精确回读，树 06eaeb663d261b8d0a6c4d43df8eae58cefe64ec；A1 显示普通回调异常被记录并不改变 Future 的结果，取消也能触发回调；此前的本地预检不作为本次正式下游执行；本次在 A1 合并回读后全新执行

继续使用同一 CPython 源码 lineage；固定 [Future.set_result](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/concurrent/futures/_base.py#L537-L552) 的 blob 6742a07753c9217802f8a267f20e7fe6ffc28fb6，先保存结果、设置 FINISHED、通知等待方，再调用回调

## RISK_CLASSIFICATION

Risk Class: FUTURE_TERMINAL_RESULT_VS_REQUIRED_CALLBACK_EFFECT
External Risk: SUPPORTED_FOR_DOCUMENTED_LIBRARY_MECHANISM_AND_CONSTRUCTED_BOUNDARY_ONLY
Local Evidence: BOUNDED_THREADPOOL_FIXTURE_ONLY
Local Applicability: HOST_NOT_TESTED
Remaining Uncertainty: 宿主是否依赖回调、清理是否完成、生产真实权限和效果回执、业务部分验收

## ORIENTATION_NOTES

不以 sleep 或执行快慢推断顺序，使用双 Event 控制工作启动和回调释放，并用 ENTER 明确回调已经进入；所有等待都有有界超时，finally 释放回调，退出 executor 后核对效果标志

```python
from concurrent.futures import ThreadPoolExecutor
from threading import Event
from datetime import datetime, timezone
import sys

print('begin',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
run=Event(); ENTER=Event(); release=Event(); callback_done=Event()
with ThreadPoolExecutor(max_workers=1) as pool:
    future=pool.submit(lambda: (run.wait(5) or (_ for _ in ()).throw(TimeoutError('fixture start')), 'local-value')[1])
    def callback(f):
        ENTER.set()
        if not release.wait(5): raise TimeoutError('fixture release')
        callback_done.set()
    future.add_done_callback(callback)
    try:
        run.set()
        assert ENTER.wait(5)
        before=(future.done(),future.result(timeout=5),callback_done.is_set())
        assert before==(True,'local-value',False)
        print('callback-entered',before)
    finally: release.set()
assert callback_done.is_set()
print('callback-drained',future.done(),future.result(),callback_done.is_set())
print('end',datetime.now(timezone.utc).isoformat())
```

| 证据截面 | Future.done | result 值 | callback_done |
| --- | --- | --- | --- |
| 回调已进入、尚未获释放 | true | local-value | false |
| 释放且 executor 退出后 | true | local-value | true |

实际运行两项断言通过，退出码0；此处任务终态可见时，回调尚未完成，之后实际收尾并观察到 callback_done=true

与 A1 的失败回调控制结合，至少区分：

- 任务结果可见：只证明该 Future 的本地结果
- 回调已开始：只证明后续处理入口被触发
- 回调已完成：还须区分正常返回、捕获异常和预期后处理是否完整
- 业务效果已验收：必须以该业务的独立效果证据和适用合同为准，不能由 Future 或 callback 标志替代

同源两次不同控制的结果不能提升为独立外部佐证，有限夹具也不能外推生产频率

## NO_DECISION_SECTION

NO_DECISION；不改变宿主任何调度或回调实现，不把当前代码行为描述为本仓已有事故，不将异常日志缺席视为业务效果已经确认

## NEXT_HANDOFF

若后续研究涉及真实必要后处理，单独固定成员终态、后处理错误、业务效果和授权状态，保留无充分回执的 UNKNOWN；本日 A1 已合并回读，A2 当前为实际下游执行候选，后续 GitHub 交付状态另验，W52 与自然月不提前结算

## BOUNDARY_CHECK

Boundary Violation: NO

未访问生产数据、真实外部接收者和宿主网络，未运行或替代原生 Actions，第三方复验 NOT_EXECUTED
