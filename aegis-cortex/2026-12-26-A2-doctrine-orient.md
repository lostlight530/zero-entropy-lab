# A2 — 2026-12-26 / 路径投影一致与前后状态一致分别判定

## CORTEX_RUN_HEADER
Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2026-12-26
Logical Timezone: Asia/Shanghai
Record Provenance: RETROSPECTIVE_RECONSTRUCTION
Task Status: RETROSPECTIVE_BOUNDED_ORIENTATION
Current Path Status: REVIEW_CANDIDATE
Evidence Class: FIXED_GIT_OBJECT_WITH_CURRENT_COUNTERMODEL
Source Identity: same historical NEXUS run and contemporaneously prepared retrospective A1
Source Authority For Claim: FIXED_GIT_PATH_MEMBERSHIP_AND_BOUNDED_MODEL_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Local Incident Evidence: NOT_ESTABLISHED
Host Applicability: RESEARCH_ONLY_NOT_A_HOST_RUNTIME_REPLAY
Original Execution Status: UNKNOWN_ORIGINAL_A2_NOT_OBSERVED
Evidence Upgrade Basis: NONE_SAME_SOURCE_LINEAGE
Source main: 1d5f58f0d3edb0f29f7755aaa3683d96ba079f95
Actual collection and execution: 2026-12-27 UTC; CPython 3.12.16 local classifier 09:21:35.931820Z–09:21:35.932276Z

## INPUT_RECORD

[同一逻辑日期的 A1 追溯候选](2026-12-26-A1-reliability-observe.md) 在本次实际核对中先形成，A2 读取同一固定来源的记录结构与清单；两份候选共同待审，A1 尚未独立远端合并/readback，原始12月26日 A1→A2实际交接 UNRESOLVED_DELIVERY_HISTORY，不从本日候选顺序推断历史交接

固定 [基线树](https://github.com/lostlight530/zero-entropy-lab/tree/b2c5f5029451a6573521fbf803919893103b1d74) 与 [接受树](https://github.com/lostlight530/zero-entropy-lab/tree/69d0d7d03cd5057d878a86a06b5f144e75f7282f) 实际读取路径集合；16项提交差分逐行比对，6 modified 的路径前后均存在，6 added 的路径前无后有，4 renamed 的新路径前无后有且旧路径前有后无，接受提交 Parent 与 manifest base 一致

## RISK_CLASSIFICATION

Risk Class: CANDIDATE_PATH_PROJECTION_AND_TRANSITION_MEMBERSHIP
External Risk: NOT_ASSESSED
Local Evidence: FIXED_HOST_PATH_METADATA_AND_CURRENT_SYNTHETIC_NEGATIVE_CONTROLS_ONLY; NO_LOCAL_EVIDENCE for ORIGINAL_AEGIS_EXECUTION
Local Applicability: HOST_NATIVE_JOB_NOT_REPLAYED
Remaining Uncertainty: 不确认文件内容、外部数据真实、工作区状态、原 A2实际执行及第三方复验

## ORIENTATION_NOTES

即使候选路径集合完整，也可能读取了错误父提交、错误的重命名旧路径状态或缺少先前成员证据；用有限分类器将父身份、路径投影和带类型的前后成员关系依次判定

```python
def classify(q):
    if q["parent"] != q["base"]:
        return "BASE_MISMATCH"
    rows = q["rows"]
    candidate = set(q["candidate"])
    names = {r["filename"] for r in rows}
    old = {r["previous_filename"] for r in rows if r["status"] == "renamed"}
    if None in old or candidate != names | old:
        return "PATH_PROJECTION_MISMATCH"
    for r in rows:
        keys = ["before", "after"] + (
            ["previous_before", "previous_after"] if r["status"] == "renamed" else [])
        if any(r[k] is None for k in keys):
            return "UNRESOLVED_MEMBERSHIP"
        expected = {"modified": (True, True), "added": (False, True),
                    "renamed": (False, True, True, False)}[r["status"]]
        if tuple(r[k] for k in keys) != expected:
            return "MEMBERSHIP_CONFLICT"
    return "PATH_TRANSITION_CONSISTENT"
```

| 样本 | 实际结果 |
| --- | --- |
| 固定原始对象 | PATH_TRANSITION_CONSISTENT |
| 错误父提交 | BASE_MISMATCH |
| 删除一项变更行 | PATH_PROJECTION_MISMATCH |
| 重命名旧路径仍存在 | MEMBERSHIP_CONFLICT |
| 重命名前路径成员状态未知 | UNRESOLVED_MEMBERSHIP |

实际运行五例，结果向量断言通过，退出码0；原始对象局部一致，四项改变为构造反例，不是历史新失败或实际错误发生频率。类别只适用于本次三种变更状态，不覆盖其他 Git 状态或路径语义

## NO_DECISION_SECTION

NO_DECISION；不能用集合一致证明内容正确、全部原生验证通过、外部科研有效或Aegis生产正常，亦不提升为跨来源独立验证

## NEXT_HANDOFF

后续合并验收须按正常权限确认候选、检查并回读确切对象；保持原始12月26日 Aegis A1/A2运行未知，不把追溯稿算作当日原始执行或补强为真实生产回执，W52与月份仍未到期

## BOUNDARY_CHECK

Boundary Violation: NO
未启动生产或补写原历史时钟，未读外部账户、未修改原始任务或正式 data；独立复验 NOT_EXECUTED
