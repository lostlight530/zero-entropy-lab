# A2 — 2026-12-29 / 等待超时、取消终态与本地效果分别判定

## CORTEX_RUN_HEADER

Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2026-12-29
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
Source main: edc38fd4d388a4674058d43d620694968dbb58a4
Source tree: 372660d896dbdb8593234afe6f91d4a7ac5096c1
Actual execution UTC: 2026-12-28T16:42:20.634379+00:00–2026-12-28T16:42:20.635208+00:00
Environment: CPython 3.12.16

## INPUT_RECORD

本日 A1 [PR #1171](https://github.com/lostlight530/zero-entropy-lab/pull/1171) 于 2026-12-28T16:41:57Z 实际合并，精确 head `6b14225cdd57c0687ab5505b97c82402a1fa9da5`，合并后主干 `edc38fd4d388a4674058d43d620694968dbb58a4` 与完整 tree `372660d896dbdb8593234afe6f91d4a7ac5096c1`、[上游记录原文](https://github.com/lostlight530/zero-entropy-lab/blob/edc38fd4d388a4674058d43d620694968dbb58a4/aegis-cortex/2026-12-29-A1-reliability-observe.md) blob `32210c45336062508034e76bb9c0deb41a34fa45` 逐项回读一致；实际回读时间 2026-12-28T16:41:59.441Z；本下游执行发生在合并和回读之后，不冒充先前预检

A1 证明已启动任务抑制取消时 wait_for 的调用者可能接收正常值；本轮增加独立于调用者返回的本地合成效果标记，比较传播取消和正常返回仍不能代表历史效果

## RISK_CLASSIFICATION

Risk Class: WAIT_FOR_CANCELLATION_TERMINAL_VS_EFFECT_EVIDENCE
External Risk: SUPPORTED_FOR_BOUNDARY_CASE_ONLY
Local Evidence: SYNTHETIC_FIXTURE_ONLY
Local Applicability: HOST_NOT_TESTED
Remaining Uncertainty: target receipt, historical authorization, real effect retention and independent verification not assessed

## ORIENTATION_NOTES

A2_RESTATEMENT_DOES_NOT_UPGRADE_A1_EVIDENCE，继承同一 CPython v3.12.16 固定实现；本次独立局部控制不是独立外部数据来源或第三方实验重现

可证伪问题：如果 TimeoutError 一定证明效果没有发生，propagate-marked 不应留下本地标记；如果 accepted 返回证明效果发生，suppress-unmarked 不应缺标记

```python
import asyncio,sys,json
from datetime import datetime,timezone
async def case(label,mark_before,suppress):
    started=asyncio.Event()
    gate=asyncio.Event()
    marks=[]
    async def worker():
        if mark_before:marks.append("local-effect")
        started.set()
        try:await gate.wait()
        except asyncio.CancelledError:
            if suppress:return "accepted"
            raise
    t=asyncio.create_task(worker())
    await started.wait()
    try:result=await asyncio.wait_for(t,0)
    except TimeoutError:result="TimeoutError"
    return [label,result,t.cancelled(),len(marks)]
async def main():
    rows=[await case("propagate-marked",True,False),await case("suppress-marked",True,True),await case("suppress-unmarked",False,True)]
    assert rows==[["propagate-marked","TimeoutError",True,1],["suppress-marked","accepted",False,1],["suppress-unmarked","accepted",False,0]]
    print(json.dumps(rows))
print("START",datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
asyncio.run(main())
print("END",datetime.now(timezone.utc).isoformat())
```

| control | caller outcome | worker cancelled | local marks |
| --- | --- | --- | --- |
| propagate-marked | TimeoutError | true | 1 |
| suppress-marked | accepted | false | 1 |
| suppress-unmarked | accepted | false | 0 |

实际原始输出：

```text
START 2026-12-28T16:42:20.634379+00:00 3.12.16
[["propagate-marked", "TimeoutError", true, 1], ["suppress-marked", "accepted", false, 1], ["suppress-unmarked", "accepted", false, 0]]
END 2026-12-28T16:42:20.635208+00:00
```

实际进程退出 0；已开始的工作根据门闸产生内存 list 标记；任务取消态、返回值与标记数分别保存，不是分布式实际历史、业务效果回执或真实撤销；此控制只用于 bounded semantics

## NO_DECISION_SECTION

保持 任务取消、调用方等待结果、真实历史效果及当前授权独立，NO_DECISION 宿主改造、实际执行、权限提升或新结论晋升

## NEXT_HANDOFF

未来采用真实独立 authority、目标 incarnation、operation/attempt、effect identity、接收回执及已确认的当前状态复核；先确定可证伪条件，未执行任何真实重试或生产写入

## BOUNDARY_CHECK

Boundary Violation: NO
当前仅有界研究，无宿主自动化、生产、外部操作、真实权限、科学独立验收或月度关闭
