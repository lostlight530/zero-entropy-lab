# A2 — 2026-12-28 / Future 单对象终态守卫不等于跨对象效果去重

## CORTEX_RUN_HEADER

Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2026-12-28
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Identity: same-day accepted A1 and CPython 3.12.16 synthetic control; same source lineage
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_AND_LOCAL_FIXTURE_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_NEW_CONTROL_NO_INDEPENDENT_SOURCE_UPGRADE
Evidence Class: DOCUMENTED_IMPLEMENTATION_AND_BOUNDED_SYNTHETIC_FIXTURE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 17924ccf18ef88d6863da719b3e6f3a196356f5f
Source tree: cf13f038d6d8df9e927ab35e5eb270df8ff1765a
Actual execution UTC: 2026-12-27T16:55:17.791183+00:00–16:55:17.791352+00:00
Environment: CPython 3.12.16

## INPUT_RECORD

本日 A1 [PR #1161](https://github.com/lostlight530/zero-entropy-lab/pull/1161) 于 2026-12-27T16:54:29Z 实际独立合并，精确 head `7f752a571be61cbe430e73562e9bed200b3be5a6`，实际主干 `17924ccf18ef88d6863da719b3e6f3a196356f5f`、完整 tree `cf13f038d6d8df9e927ab35e5eb270df8ff1765a` 与 [固定上游正文](https://github.com/lostlight530/zero-entropy-lab/blob/17924ccf18ef88d6863da719b3e6f3a196356f5f/aegis-cortex/2026-12-28-A1-reliability-observe.md) blob `36098516daf613c655268dddcddd4790d85bccd9` 重新读取匹配. A2 在独立合并、主干与原文回读之后重新执行，不将之前任何预检或草稿当作本次正式下游执行

A1 观察同一个 Future 在终态拒绝再次 set_result，取消后亦拒绝结果注入. 本轮利用不同 Future 对象构造同一逻辑目标和操作身份，判断对象终态守卫是否足以防止跨对象逻辑重复效果.

## RISK_CLASSIFICATION

Risk Class: FUTURE_TERMINAL_OBJECT_VS_LOGICAL_EFFECT_IDENTITY
External Risk: SUPPORTED_FOR_BOUNDARY_CASE_ONLY
Local Evidence: SYNTHETIC_FIXTURE_ONLY
Local Applicability: HOST_NOT_TESTED
Remaining Uncertainty: target receipt, authorization, cross-process concurrency, durable effects and external acceptance not assessed

## ORIENTATION_NOTES

A2_RESTATEMENT_DOES_NOT_UPGRADE_A1_EVIDENCE，继承同一 CPython v3.12.16 固定实现来源，新增本地断言不构成第三方科学复现

可证伪问题：若单个 Future 的终态守卫足以证明逻辑操作只发生一次，那么不同 Future 对象以相同目标和操作键完成时也应拒绝重复. 若三个对象均终止而逻辑键相同，则该解释不成立

```python
from concurrent.futures import Future, InvalidStateError
f1,f2,f3=Future(),Future(),Future()
for f,payload in ((f1,"same"),(f2,"same"),(f3,"different")):
    f.set_result(("target-X","op-7",payload))
try: f1.set_result(("target-X","op-7","second"))
except InvalidStateError: pass
else: raise AssertionError("duplicate Future terminal result")
assert all(f.done() for f in (f1,f2,f3))
weak=[]; guard={}
for f in (f1,f2,f3):
    target,op,payload=f.result()
    weak.append((target,op,payload))
    key=(target,op)
    if key not in guard: guard[key]=payload
assert len(weak)==3 and len(guard)==1
assert guard[("target-X","op-7")]=="same"
```

| 同一目标操作的候选 | Future result | 对照判定 |
|---|---|---|
| 首个对象，same | 返回 | ACCEPT |
| 第二对象，same | 返回 | EXACT_REPLAY |
| 第三对象，different | 返回 | BODY_CONFLICT |

实际三份 Future 均已终止，单对象第二次 set_result 拒绝；弱 dispatch 代理计数 3，显式 synthetic key/payload 代理只接受 1，实际断言退出 0. 这仅是单进程 Python dict/list 模型，不是生产 durable dedup、并发安全或真实 effect receipt.实际执行的比较还将相等 replay 与不同正文 conflict 分开，不能把两个未新增效果的路径视为相同历史证据.

## NO_DECISION_SECTION

EXTERNAL_RISK_SUPPORTED_FOR_SYNTHETIC_BOUNDARY / LOCAL_INCIDENT_NOT_ESTABLISHED. 保留 Future 对象、目标 incarnation、逻辑 operation/attempt、effect payload 与真实接受回执单独验证. 不为本地模型自动升级生产 dedup、reconciliation 或重试许可.

## NEXT_HANDOFF

未来复验需区分进程内与独立持久化目标、覆盖范围、提交以及权限，保留同键不同正文的负例；实际目标回执与后续读取必须独立确认，不实施真实重试.

## BOUNDARY_CHECK

Boundary Violation: NO
当前仅有界本地研究，无宿主、调度、真实权限、生产写入、外部效果、独立第三方或月度关闭
