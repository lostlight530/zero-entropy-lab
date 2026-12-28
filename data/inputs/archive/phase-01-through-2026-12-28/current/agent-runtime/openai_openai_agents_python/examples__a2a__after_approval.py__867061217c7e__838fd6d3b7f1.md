# openai/openai-agents-python · examples/a2a/after_approval.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/after_approval.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/after_approval.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `867061217c7ee64f49e9fa886a528aba370f49db` |
| 摄取时间 | `2026-12-19T00:57:30.030882+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_after_approval_py` |

## 本次变化

- 新增行数 `53`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Check the order record after an approved reservation loses its confirmation."""

import asyncio

from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import Task, TaskState

from agents import Agent, RunConfig, RunContextWrapper
from agents.decorators import tool
from agents.extensions.a2a import A2AExecutor
from agents.testing import ScriptedModel, function_call
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import LocalApprovals, local_handler, request


async def main() -> None:
    # The application knows which order belongs to this customer.
    order_id = "order-7"
    warehouse: dict[str, int] = {}

    @tool(needs_approval=True, failure_error_function=None)
    async def reserve(ctx: RunContextWrapper[str], quantity: int) -> str:
        warehouse[ctx.context] = quantity
        raise ConnectionError("The warehouse did not return a receipt.")

    model = ScriptedModel([[function_call("reserve", {"quantity": 2}, call_id="reservation")]])
    agent = Agent[str](name="Inventory", model=model, tools=[reserve])
    decisions = LocalApprovals(agent)
    executor = A2AExecutor(
        agent,
        run_config=RunConfig(tracing_disabled=True),
        prepare=lambda request: {"context": order_id},
        approvals=decisions,
    )
    async with local_handler(executor, InMemoryTaskStore()) as handler:
        order = await handler.on_message_send(request("Reserve two mugs"), ServerCallContext())
        assert isinstance(order, Task) and order.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
        decisions.decide(order.id, approve=True)
        result = await handler.on_message_send(
            request("Check decision", task_id=order.id), ServerCallContext()
        )
        assert isinstance(result, Task) and result.status.state == TaskState.TASK_STATE_FAILED
        print(TaskState.Name(result.status.state))

    # Reconcile the original order before considering another request.
    print(f"The warehouse reserved {warehouse[order_id]} mugs for {order_id}.")


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 867061217c7ee64f49e9fa886a528aba370f49db

@@ -0,0 +1,53 @@

+"""Check the order record after an approved reservation loses its confirmation."""
+
+import asyncio
+
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import Task, TaskState
+
+from agents import Agent, RunConfig, RunContextWrapper
+from agents.decorators import tool
+from agents.extensions.a2a import A2AExecutor
+from agents.testing import ScriptedModel, function_call
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import LocalApprovals, local_handler, request
+
+
+async def main() -> None:
+    # The application knows which order belongs to this customer.
+    order_id = "order-7"
+    warehouse: dict[str, int] = {}
+
+    @tool(needs_approval=True, failure_error_function=None)
+    async def reserve(ctx: RunContextWrapper[str], quantity: int) -> str:
+        warehouse[ctx.context] = quantity
+        raise ConnectionError("The warehouse did not return a receipt.")
+
+    model = ScriptedModel([[function_call("reserve", {"quantity": 2}, call_id="reservation")]])
+    agent = Agent[str](name="Inventory", model=model, tools=[reserve])
+    decisions = LocalApprovals(agent)
+    executor = A2AExecutor(
+        agent,
+        run_config=RunConfig(tracing_disabled=True),
+        prepare=lambda request: {"context": order_id},
+        approvals=decisions,
+    )
+    async with local_handler(executor, InMemoryTaskStore()) as handler:
+        order = await handler.on_message_send(request("Reserve two mugs"), ServerCallContext())
+        assert isinstance(order, Task) and order.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
+        decisions.decide(order.id, approve=True)
+        result = await handler.on_message_send(
+            request("Check decision", task_id=order.id), ServerCallContext()
+        )
+        assert isinstance(result, Task) and result.status.state == TaskState.TASK_STATE_FAILED
+        print(TaskState.Name(result.status.state))
+
+    # Reconcile the original order before considering another request.
+    print(f"The warehouse reserved {warehouse[order_id]} mugs for {order_id}.")
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
