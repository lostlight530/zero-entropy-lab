# A1 — 2026-12-26 / 候选路径与提交变更行的口径

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2026-12-26
Logical Timezone: Asia/Shanghai
Record Provenance: RETROSPECTIVE_RECONSTRUCTION
Task Status: RETROSPECTIVE_BOUNDED_OBSERVATION
Current Path Status: REVIEW_CANDIDATE
Evidence Class: HISTORICAL_FIXED_GIT_OBJECT_AND_NATIVE_JOB_LOG_WITH_CURRENT_LOCAL_CONTROL
Source Identity: NEXUS run 51880300707 / job 160397844567 / accepted commit 69d0d7d03cd5057d878a86a06b5f144e75f7282f
Source Authority For Claim: HOST_GIT_PATH_TRANSITION_AND_NATIVE_JOB_LOG_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Local Incident Evidence: NOT_ESTABLISHED
Host Applicability: RESEARCH_ONLY_NOT_A_HOST_RUNTIME_REPLAY
Original Execution Status: UNKNOWN_ORIGINAL_A1_NOT_OBSERVED
Evidence Upgrade Basis: NONE_FOR_ORIGINAL_EXECUTION
Source main: 1d5f58f0d3edb0f29f7755aaa3683d96ba079f95
Actual collection and execution: 2026-12-27 UTC; CPython 3.12.16 local comparison 09:21:20.584346Z–09:21:20.584379Z

## INPUT_RECORD

12月26日独立A1/A2原始截止记录分别在 [#1139](https://github.com/lostlight530/zero-entropy-lab/pull/1139) 与 [#1140](https://github.com/lostlight530/zero-entropy-lab/pull/1140) 保留未观察到当日原生 Aegis 的状态；12月27日现行主干仍无该日期原生路径，未取得原始 Aegis A1 运行回执，本稿不复原当时未知行为或将下列原生 NEXUS 工作流认作 Aegis 自身运行

沿用12月25日对独立终态与效果集合的区分，研究可核验的问题是同一次提交中候选路径数是否必须等于 GitHub 提交变更行数；固定真实12月26日来源，仅于12月27日执行新的有界对账

## EXTERNAL_SOURCE_RECORDS

Source ID: ZERO-NEXUS-20261226-RUN-51880300707
URL: https://github.com/lostlight530/zero-entropy-lab/actions/runs/51880300707
Evidence Tier: PRIMARY_NATIVE_RUN_LOG_AND_FIXED_GIT_OBJECT
External Evidence: NOT_USED
Confidence: VERIFIED_FOR_FIXED_PATH_PROJECTION_ONLY
Uncertainty: 原 Aegis 执行、ZIP 原始字节、科学结论与第三方独立复现未知

- [Job 160397844567](https://github.com/lostlight530/zero-entropy-lab/actions/runs/51880300707/job/160397844567) 工具回读原生日志：2026-12-26T01:55:40.5466090Z 生成 CANDIDATE_READY manifest，内含20个 candidate_paths；01:55:43.3566854Z 记录远端推送 b2c5f502..69d0d7d0，随后01:55:43.3705842Z 实际 APPLY_OUTCOME: APPLIED
- [固定基线](https://github.com/lostlight530/zero-entropy-lab/commit/b2c5f5029451a6573521fbf803919893103b1d74) 与 [固定接受提交](https://github.com/lostlight530/zero-entropy-lab/commit/69d0d7d03cd5057d878a86a06b5f144e75f7282f) 的 Parent 实际一致；后者 GitHub Commit API 返回16项变更行（6 modified，6 added，4 renamed）
- 同次运行另一 job 160397844371 为只读验收成功，候选与应用 job 为成功；各12/26个步骤，不能单靠步骤状态证明应用，须与实际推送和固定提交对账；ZIP artifact 17885306826 的存在来自日志，原始 ZIP 字节未读取

## RAW_RELIABILITY_SIGNAL_LOG

在12月27日取回原始候选路径列表及固定提交 API 文件行，使用下列等价集合投影实际运行，保留旧路径而非只数新路径

```python
c = set(manifest["candidate_paths"])
new = {r["filename"] for r in rows}
old = {r["previous_filename"] for r in rows if r["status"] == "renamed"}
assert None not in old
assert len(c) == 20 and len(rows) == len(new) == 16 and len(old) == 4
assert c - new == old and c == new | old and not (new & old)
assert sum(r["status"] == "renamed" for r in rows) == 4
```

实际退出码0，四项断言通过；候选20个、变更行16、新路径16、重命名前路径4、只比较新路径得到4个表面缺项，联合投影后真正缺项0、额外项0

这推翻了本次夹具中“候选路径数必等于提交变更行数”的判断，不是遗漏了4个候选步骤，也不证明每个文件内容的科研正确性；GitHub 的 rename 是差分表示，不等于另一个独立生产动作

## NEXT_HANDOFF

当日缺失的 A2 仅允许后续有界追溯：区分候选路径集合、具体变更行语义、父提交身份和前后路径存在性，不扩大到文件内容验收、外部效果或生产任务完成

## BOUNDARY_CHECK

Boundary Violation: NO
未操作生产数据、未启动原生调度、未重新写入历史回执，12月26日原 Aegis 执行继续未知，独立科研复验 NOT_EXECUTED
