# A1 — 2026-12-27 / Future 回调失败与 Future 结果分账

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2026-12-27
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Source Status: VERIFIED_SOURCE_SCOPE
Current Path Status: REVIEW_CANDIDATE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython v3.12.16 immutable source commit 2c2462afc5d978d31f3d073001fc202d269917ff
Source Authority For Claim: PRIMARY_LIBRARY_DOCUMENTATION_AND_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Local Incident Evidence: NOT_ESTABLISHED
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE
Source main: d7b0746f3074baaacff35eb3e40fc0dd6df711d5
Actual execution UTC: 2026-12-27T11:54:36.603309+00:00–2026-12-27T11:54:36.605915+00:00
Environment: CPython 3.12.16

## INPUT_RECORD

12月25日的早退研究区分调用结果和成员终态，12月26日的历史追溯稿不证明当日原生执行；本日进一步观察一个不同的机制，已完成 Future 的结果是否覆盖注册回调的成功，以及回调是否只在任务成功时触发

读取现行主干 d7b0746f3074baaacff35eb3e40fc0dd6df711d5 的 [Aegis 证据合同](https://github.com/lostlight530/zero-entropy-lab/blob/d7b0746f3074baaacff35eb3e40fc0dd6df711d5/aegis-cortex/EVIDENCE_POLICY.md) 与同仓历史 Daily，当前树未见本日 A1/A2 路径，未发现开放 PR；本稿记录本日实际另行授权的有界观察，不替代宿主 NEXUS、独立 A1/A2 或 Ballast

## EXTERNAL_SOURCE_RECORDS

Source ID: CPYTHON-31216-DONE-CALLBACK
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/concurrent.futures.rst#L406-L420
Evidence Tier: PRIMARY_API_DOCUMENTATION_AND_IMPLEMENTATION
External Evidence: FIXED_SOURCE_AND_BOUNDED_LOCAL_CONTROL
Confidence: VERIFIED_FOR_DOCUMENTED_SEMANTICS_AND_LISTED_FIXTURES_ONLY
Local Evidence Available: YES_FOR_LOCAL_LIBRARY_FIXTURE_ONLY
Uncertainty: 宿主使用场景、真实业务回调、网络、权限与外部效果未验证
Accessed: 2026-12-27 (UTC)
Tag date: 2026-10-25T18:26:09Z (annotated tag; source publication and execution are separate)

固定 tag v3.12.16 指向提交 2c2462afc5d978d31f3d073001fc202d269917ff；文档 Git blob b6ddd4d7b9d9a36b67850d5fd45013b664892102，源码 [callback invocation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/concurrent/futures/_base.py#L337-L342) 与 [add_done_callback](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/concurrent/futures/_base.py#L408-L426) 同一源码 blob 6742a07753c9217802f8a267f20e7fe6ffc28fb6

该版本 API 的回调适用于取消或完成，若已进入终态，则直接执行后注册的回调；常规 Exception 会记录日志但不传播，BaseException 行为未定义，本次不测试后者

## RAW_RELIABILITY_SIGNAL_LOG

以下本地夹具使用 Future 单元测试接口，不调用真实服务、不产生外部业务效果

```python
import concurrent.futures as cf
from concurrent.futures import _base
import logging
from datetime import datetime, timezone
import sys
from collections import Counter

class Capture(logging.Handler):
    def __init__(self):
        super().__init__(); self.errors=[]
    def emit(self, record):
        self.errors.append(record.levelname)

assert sys.version_info[:2] == (3, 12)
print('begin',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
capture=Capture()
logger=_base.LOGGER
logger.addHandler(capture)
old_level, old_prop = logger.level, logger.propagate
logger.setLevel(logging.ERROR); logger.propagate=False
try:
    events=[]
    def bad(f):
        events.append('bad'); raise ValueError('fixture')
    def good(f):
        events.append('good')
    f=cf.Future(); f.add_done_callback(bad); f.add_done_callback(good)
    f.set_result('local-value')
    assert f.result()=='local-value' and events==['bad','good']
    assert capture.errors==['ERROR']
    print('registered-before',f.result(),','.join(events),dict(Counter(capture.errors)))
    f.add_done_callback(bad)
    assert f.result()=='local-value' and events==['bad','good','bad']
    assert capture.errors==['ERROR','ERROR']
    print('registered-after',f.result(),','.join(events),dict(Counter(capture.errors)))
    g=cf.Future(); g.add_done_callback(good)
    assert g.cancel() and g.cancelled() and events[-1]=='good'
    try: g.result()
    except cf.CancelledError: cancelled=True
    else: cancelled=False
    assert cancelled
    print('cancelled','observer-called',cancelled)
finally:
    logger.removeHandler(capture); logger.setLevel(old_level); logger.propagate=old_prop
print('end',datetime.now(timezone.utc).isoformat())
```

| 夹具 | 实际结果 | 回调／日志证据 |
| --- | --- | --- |
| 完成前注册 bad、good | local-value | bad,good；ERROR 1 |
| 完成后注册 bad | local-value | bad,good,bad；累计 ERROR 2 |
| pending Future 取消 | result 抛 CancelledError | good 被调用 |

实际退出码0，断言通过；第一个回调失败没有覆盖 Future 的既有成功结果，后续 good 仍被调用，后注册的 bad 也不改变该结果；取消的 Future 同样触发观察回调

构造反例驳回“future.result 返回成功值即可证明所有后处理均成功”及“执行了回调即可证明任务成功”两种泛化判断；只记录了同一次本地控制，不计算生产发生率

## NEXT_HANDOFF

同日 A2 检查在回调仍未完成时 Future 结果是否已经可见，并把任务终态、回调状态、必要后处理与外部业务效果分开；A1 当前为审阅候选，尚不宣称已完成远端交接

## BOUNDARY_CHECK

Boundary Violation: NO

未改变宿主运行、正式数据、原生日程、现行静态 doctrine 或历史日期；宿主本地事故 NOT_ESTABLISHED，第三方独立复验 NOT_EXECUTED
