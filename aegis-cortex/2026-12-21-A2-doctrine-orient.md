# A2 — 2026-12-21 / 把等待、工作终态与接收凭证分开记录

## CORTEX_RUN_HEADER
Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2026-12-21
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source main: `3172490563d713b9db7c72a5bb77d5eec14d14f8`

## 继承和反例

[原生 A1](2026-12-21-A1-reliability-observe.md) 的单 worker 实验为同一证据谱系，不是独立 A 系列，也不假定候选已合并。于 2026-12-21T04:01:12.343Z 实跑 JavaScript 三分法合成模型，三组断言均得预期：

| 调用方状态 | 工作状态 | 目标回执 |
| --- | --- | --- |
| TIMEOUT | RUNNING | UNKNOWN |
| TIMEOUT | ENDED | LOCAL_FIXTURE_RECEIPT |
| RETURNED | ENDED | UNKNOWN |

唯一承认回执的情形是合成接收账本存在精确操作标识。模型不调用网络、不发送重试，也不能证明 CPython 再复现或接收方的可信身份。留存 RETURNED 但无回执的反例，以防把返回和效果相加

## 归档判断

EXTERNAL_RISK_SUPPORTED / LOCAL_INCIDENT_NOT_ESTABLISHED。只建议记录 caller_wait、worker_terminal、target_receipt 三个独立字段，决定真实重试仍需查明目标、操作、授权与接收方回执。没有变更本仓宿主、策略或调度
