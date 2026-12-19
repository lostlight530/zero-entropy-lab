# openai/openai-agents-python · examples/a2a/approval.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/approval.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/approval.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `61084ed0e6b46fc422779812a4a4edc4ea34ff5c` |
| 摄取时间 | `2026-12-19T00:57:30.712054+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_approval_py` |

## 本次变化

- 新增行数 `61`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Pause for local approval, replace the A2A executor, then resume a reservation."""

import argparse
import asyncio

from a2a.helpers import get_artifact_text
from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import Task, TaskState

from agents import Agent, RunConfig
from agents.extensions.a2a import A2AExecutor
from agents.testing import ScriptedModel, function_call
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import LocalApprovals, local_handler, request, reserve


async def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reject", action="store_true", help="Reject the reservation locally.")
    args = parser.parse_args()
    model = ScriptedModel([[function_call("reserve", {"quantity": 2}, call_id="order-1")]])
    agent = Agent(
        name="Inventory", model=model, tools=[reserve], tool_use_behavior="stop_on_first_tool"
    )
    approvals = LocalApprovals(agent)
    store = InMemoryTaskStore()
    config = RunConfig(tracing_disabled=True)

    first = A2AExecutor(agent, approvals=approvals, run_config=config)
    async with local_handler(first, store) as handler:
        order = await handler.on_message_send(
            request("Reserve two blue mugs."), ServerCallContext()
        )
        assert isinstance(order, Task) and order.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
        print("Waiting for approval")

    # A new executor can use the same public task store and private checkpoint store.
    second = A2AExecutor(agent, approvals=approvals, run_config=config)
    async with local_handler(second, store) as handler:
        pending = await handler.on_message_send(
            request("Approved", task_id=order.id), ServerCallContext()
        )
        assert (
            isinstance(pending, Task)
            and pending.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
        )
        print("New worker still needs a local decision")

        approvals.decide(order.id, approve=not args.reject)
        done = await handler.on_message_send(
            request("Check decision", task_id=order.id), ServerCallContext()
        )
        assert isinstance(done, Task) and done.status.state == TaskState.TASK_STATE_COMPLETED
        print(get_artifact_text(done.artifacts[0]))


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 61084ed0e6b46fc422779812a4a4edc4ea34ff5c

@@ -0,0 +1,61 @@

+"""Pause for local approval, replace the A2A executor, then resume a reservation."""
+
+import argparse
+import asyncio
+
+from a2a.helpers import get_artifact_text
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import Task, TaskState
+
+from agents import Agent, RunConfig
+from agents.extensions.a2a import A2AExecutor
+from agents.testing import ScriptedModel, function_call
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import LocalApprovals, local_handler, request, reserve
+
+
+async def main() -> None:
+    parser = argparse.ArgumentParser(description=__doc__)
+    parser.add_argument("--reject", action="store_true", help="Reject the reservation locally.")
+    args = parser.parse_args()
+    model = ScriptedModel([[function_call("reserve", {"quantity": 2}, call_id="order-1")]])
+    agent = Agent(
+        name="Inventory", model=model, tools=[reserve], tool_use_behavior="stop_on_first_tool"
+    )
+    approvals = LocalApprovals(agent)
+    store = InMemoryTaskStore()
+    config = RunConfig(tracing_disabled=True)
+
+    first = A2AExecutor(agent, approvals=approvals, run_config=config)
+    async with local_handler(first, store) as handler:
+        order = await handler.on_message_send(
+            request("Reserve two blue mugs."), ServerCallContext()
+        )
+        assert isinstance(order, Task) and order.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
+        print("Waiting for approval")
+
+    # A new executor can use the same public task store and private checkpoint store.
+    second = A2AExecutor(agent, approvals=approvals, run_config=config)
+    async with local_handler(second, store) as handler:
+        pending = await handler.on_message_send(
+            request("Approved", task_id=order.id), ServerCallContext()
+        )
+        assert (
+            isinstance(pending, Task)
+            and pending.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
+        )
+        print("New worker still needs a local decision")
+
+        approvals.decide(order.id, approve=not args.reject)
+        done = await handler.on_message_send(
+            request("Check decision", task_id=order.id), ServerCallContext()
+        )
+        assert isinstance(done, Task) and done.status.state == TaskState.TASK_STATE_COMPLETED
+        print(get_artifact_text(done.artifacts[0]))
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
