# microsoft/agent-framework · docs/decisions/0062-python-agent-loop-budgets.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) |
| 来源文件 | [docs/decisions/0062-python-agent-loop-budgets.md](https://github.com/microsoft/agent-framework/blob/e48a96ed0026881e20c1cace1cf514922aca7390/docs/decisions/0062-python-agent-loop-budgets.md) |
| 来源版本 | `e48a96ed0026881e20c1cace1cf514922aca7390` |
| 来源目录 Tree | `da4a5ee5d1598db0534b30f75019dc8fe51caee2` |
| 来源内容 Blob | `993c9ca66c65d9bd98cfbf648f6363f6e0688476` |
| 摄取时间 | `2026-12-18T01:03:57.617878+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_microsoft_agent_framework_docs_decisions_0062_python_agent_loop_budgets_md` |

## 本次变化

- 新增行数 `39`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- Meter Python agent loops at the iteration boundary
- Context and Problem Statement
- Decision Drivers
- Considered Options
- Decision Outcome

<details>
<summary>展开完整外部原文</summary>

---
status: proposed
date: 2026-12-17
deciders: ["@eavanvalkenburg"]
---

# Meter Python agent loops at the iteration boundary

## Context and Problem Statement

[Issue #8862](https://github.com/microsoft/agent-framework/issues/8862) asks for token, cost, and duration limits for
agent loops. The application needs to carry prior spend forward without confusing it with the current run's usage.
This design supersedes [PR #9164](https://github.com/microsoft/agent-framework/pull/9164) by @marklicata.

## Decision Drivers

- Stop before a new iteration or judge call once the observed limit is reached.
- Keep accounting local to the loop invocation. Do not mix in judge or child-agent usage.
- Preserve completed approval requests. Do not present an interrupted stream as a successful response.

## Considered Options

- **Context provider:** Can report spend after a turn. Does not own the loop stop or the pending stream read.
- **Chat or general agent middleware:** Can meter individual model requests, even without an agent loop. Enforcing the
  loop limit would also need a shared ledger and a separate termination protocol.
- **Agent loop middleware:** Owns dispatch, the finalized iteration response, and the final loop exit reason. It cannot
  assign separate prices to several models or rate tiers within one iteration.

## Decision Outcome

Add opt-in `AgentBudget` to Python `AgentLoopMiddleware`. Check seeds before dispatch and meter finalized iterations
before the iteration cap or judge. The final response reports prior and newly observed spend separately. Default
pricing is not assumed: applications supply a rate map or a response-pricing callback. For per-model-request prices
or a ledger across agents, use application-owned accounting at the appropriate boundary.

Check duration between non-streaming iterations; do not cancel in-flight calls in that mode. With streaming, also
bound setup, pending reads, and finalization. A deadline expiring during streaming work closes that work and raises
an error. A deadline reached at a completed iteration boundary returns a normal loop result. Do not roll back work
already committed, persist an interrupted iteration as a completed turn, or release an unfinished approval request.

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 993c9ca66c65d9bd98cfbf648f6363f6e0688476

@@ -0,0 +1,39 @@

+---
+status: proposed
+date: 2026-12-17
+deciders: ["@eavanvalkenburg"]
+---
+
+# Meter Python agent loops at the iteration boundary
+
+## Context and Problem Statement
+
+[Issue #8862](https://github.com/microsoft/agent-framework/issues/8862) asks for token, cost, and duration limits for
+agent loops. The application needs to carry prior spend forward without confusing it with the current run's usage.
+This design supersedes [PR #9164](https://github.com/microsoft/agent-framework/pull/9164) by @marklicata.
+
+## Decision Drivers
+
+- Stop before a new iteration or judge call once the observed limit is reached.
+- Keep accounting local to the loop invocation. Do not mix in judge or child-agent usage.
+- Preserve completed approval requests. Do not present an interrupted stream as a successful response.
+
+## Considered Options
+
+- **Context provider:** Can report spend after a turn. Does not own the loop stop or the pending stream read.
+- **Chat or general agent middleware:** Can meter individual model requests, even without an agent loop. Enforcing the
+  loop limit would also need a shared ledger and a separate termination protocol.
+- **Agent loop middleware:** Owns dispatch, the finalized iteration response, and the final loop exit reason. It cannot
+  assign separate prices to several models or rate tiers within one iteration.
+
+## Decision Outcome
+
+Add opt-in `AgentBudget` to Python `AgentLoopMiddleware`. Check seeds before dispatch and meter finalized iterations
+before the iteration cap or judge. The final response reports prior and newly observed spend separately. Default
+pricing is not assumed: applications supply a rate map or a response-pricing callback. For per-model-request prices
+or a ledger across agents, use application-owned accounting at the appropriate boundary.
+
+Check duration between non-streaming iterations; do not cancel in-flight calls in that mode. With streaming, also
+bound setup, pending reads, and finalization. A deadline expiring during streaming work closes that work and raises
+an error. A deadline reached at a completed iteration boundary returns a normal loop result. Do not roll back work
+already committed, persist an interrupted iteration as a completed turn, or release an unfinished approval request.
```

</details>
