# A1 — 2026-12-28 / Future 二次终态写入不等于真实效果去重

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2026-12-28
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Source Status: VERIFIED_SOURCE_SCOPE
Current Path Status: REVIEW_CANDIDATE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython v3.12.16 immutable source commit 2c2462afc5d978d31f3d073001fc202d269917ff
Source Authority For Claim: PRIMARY_LIBRARY_DOCUMENTATION_AND_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 235acddced130ac6ce9ab4e3b848017ab5d99303
Actual execution UTC: 2026-12-27T16:27:17.520881+00:00–2026-12-27T16:27:17.521212+00:00
Environment: CPython 3.12.16

## INPUT_RECORD

昨日 A1/A2 区分 Future 已终止与回调完成，今日考察已经终结的 Future 自身对再次写入结果的拒绝，区别于实际目标端效果去重.不重复昨日回调控制，也不把本地对象终态守卫推断为分布式 exactly-once.

- [前一日 observation](https://github.com/lostlight530/zero-entropy-lab/blob/235acddced130ac6ce9ab4e3b848017ab5d99303/aegis-cortex/2026-12-27-A1-reliability-observe.md)
- [现行证据合同](https://github.com/lostlight530/zero-entropy-lab/blob/235acddced130ac6ce9ab4e3b848017ab5d99303/aegis-cortex/EVIDENCE_POLICY.md)；固定主干树 `2d49083b2bad1326ce29c6b5e48de21d7b4c757e`
- 本次为当前日期独立有界本地研究，不替代原生 NEXUS 调度、独立维护 A1/A2 或另一研究生产者

## EXTERNAL_SOURCE_RECORDS

Source ID: CPYTHON-31216-FUTURE-TERMINAL-WRITE
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/concurrent.futures.rst#L424-L454
Evidence Tier: PRIMARY_API_DOCUMENTATION_AND_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Uncertainty: host runtime, real authorization, external effect acceptance and independent third-party replication not assessed

文档 blob b6ddd4d7b9d9a36b67850d5fd45013b664892102，固定 [Future.set_result](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/concurrent/futures/_base.py#L537-L552) blob 6742a07753c9217802f8a267f20e7fe6ffc28fb6，CANCELLED/CANCELLED_AND_NOTIFIED/FINISHED 状态拒绝重复结果，不能证明外部服务采用相同状态机.

## RAW_RELIABILITY_SIGNAL_LOG

可证伪假设：单个 Future 的终态写入守卫会拒绝第二个结果或取消后结果写入；正在运行的 Future 则不因 cancel 调用必然进入取消态

| 对照 | 观测结果 |
|---|---|
| 首次完成后再次 set_result | InvalidStateError，result 仍 first |
| 在 pending 取消后 set_result | InvalidStateError，cancelled 仍 true |
| running 取消请求 | cancel 返回 false；之后 accepted result |

```python
from concurrent.futures import Future, InvalidStateError
f=Future(); f.set_result("first")
try: f.set_result("second")
except InvalidStateError: assert f.result()=="first"
else: raise AssertionError("duplicate accepted")
g=Future(); assert g.cancel()
try: g.set_result("late")
except InvalidStateError: assert g.cancelled()
else: raise AssertionError("cancelled accepted")
h=Future(); assert h.set_running_or_notify_cancel()
assert not h.cancel()
h.set_result("accepted"); assert h.result()=="accepted"
```

实际三组对照均满足断言，进程退出 0.使用 Future 测试接口只研究一个 Python 对象，未调用网络、生产系统、真实目标或持久化账本；重复函数调用被拒绝不直接证明真实效果去重，当前没有本地生产事故证据.

## DELIVERY_REVALIDATION

Post-A1/A2 delivery preflight reread the current main `5a4f90cb7dd45ef801a1ca88d3210bb3f00725e0`, tree `a5aefaeab8ba619e249a6870201c102afd4956b2`. Original research source main and actual execution time above remain unchanged. Current evidence-policy, checker, prior native source identities match the original source pin; no Dec28 same-task path was present in that fresh complete tree

## NEXT_HANDOFF

A2 只能在本日 A1 实际独立接受并从新 main 回读精确 blob 后执行.建议在两份 Future 对象与同一合成目标标识之间构造独立控制，看对象终态守卫能否区分真实效果身份；不执行真实重试.

## BOUNDARY_CHECK

Boundary Violation: NO
本地合成控制仅支持文档及实际 CPython 版本条件，未执行宿主改动、调度、网络、真实授权或独立第三方复核
