# openai/openai-agents-python · examples/a2a/approval_progress.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/approval_progress.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/approval_progress.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `1e5b21b4e46ab3fcfe38501a86e1452665f8b8da` |
| 摄取时间 | `2026-12-19T00:57:31.057841+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_approval_progress_py` |

## 本次变化

- 新增行数 `71`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Supply a fresh publisher to an approved tool when its run resumes."""

import asyncio

from a2a.helpers import get_artifact_text
from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import GetTaskRequest, SubscribeToTaskRequest, Task, TaskState, TaskStatusUpdateEvent
from a2a.utils.errors import UnsupportedOperationError

from agents import Agent, RunConfig, RunContextWrapper
from agents.decorators import tool
from agents.extensions.a2a import A2AExecutor, A2APublisher, with_publisher
from agents.testing import ScriptedModel, function_call
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import LocalApprovals, local_handler, request


@tool(needs_approval=True)
async def reserve(ctx: RunContextWrapper[A2APublisher]) -> str:
    await ctx.context("Booking approved inventory")
    return "Reserved"


async def main() -> None:
    model = ScriptedModel([[function_call("reserve", {}, call_id="order")]])
    agent = Agent[A2APublisher](
        name="Inventory", model=model, tools=[reserve], tool_use_behavior="stop_on_first_tool"
    )
    decisions = LocalApprovals(agent)
    executor = A2AExecutor(
        agent,
        run_config=RunConfig(tracing_disabled=True),
        prepare=lambda request: {"context": with_publisher(lambda publish: publish)},
        approvals=decisions,
    )
    async with local_handler(executor, InMemoryTaskStore()) as handler:
        order = await handler.on_message_send(request("Reserve"), ServerCallContext())
        assert isinstance(order, Task) and order.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
        print("Paused")
        decisions.decide(order.id, approve=True)
        # Resume once, then subscribe to get a task snapshot before incremental updates.
        followup = request("Check decision", task_id=order.id)
        followup.configuration.return_immediately = True
        active = await handler.on_message_send(followup, ServerCallContext())
        assert isinstance(active, Task)
        lookup = GetTaskRequest(id=order.id)
        try:
            if active.status.state == TaskState.TASK_STATE_WORKING:
                async for event in handler.on_subscribe_to_task(
                    SubscribeToTaskRequest(id=order.id), ServerCallContext()
                ):
                    if isinstance(event, (Task, TaskStatusUpdateEvent)):
                        print(TaskState.Name(event.status.state))
                        for part in event.status.message.parts:
                            print(part.text)
        except UnsupportedOperationError:
            # A fast tool may have completed before the subscription started.
            result = await handler.on_get_task(lookup, ServerCallContext())
            if result.status.state != TaskState.TASK_STATE_COMPLETED:
                raise
        else:
            result = await handler.on_get_task(lookup, ServerCallContext())
        assert result.status.state == TaskState.TASK_STATE_COMPLETED
        print(get_artifact_text(result.artifacts[0]))


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 1e5b21b4e46ab3fcfe38501a86e1452665f8b8da

@@ -0,0 +1,71 @@

+"""Supply a fresh publisher to an approved tool when its run resumes."""
+
+import asyncio
+
+from a2a.helpers import get_artifact_text
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import GetTaskRequest, SubscribeToTaskRequest, Task, TaskState, TaskStatusUpdateEvent
+from a2a.utils.errors import UnsupportedOperationError
+
+from agents import Agent, RunConfig, RunContextWrapper
+from agents.decorators import tool
+from agents.extensions.a2a import A2AExecutor, A2APublisher, with_publisher
+from agents.testing import ScriptedModel, function_call
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import LocalApprovals, local_handler, request
+
+
+@tool(needs_approval=True)
+async def reserve(ctx: RunContextWrapper[A2APublisher]) -> str:
+    await ctx.context("Booking approved inventory")
+    return "Reserved"
+
+
+async def main() -> None:
+    model = ScriptedModel([[function_call("reserve", {}, call_id="order")]])
+    agent = Agent[A2APublisher](
+        name="Inventory", model=model, tools=[reserve], tool_use_behavior="stop_on_first_tool"
+    )
+    decisions = LocalApprovals(agent)
+    executor = A2AExecutor(
+        agent,
+        run_config=RunConfig(tracing_disabled=True),
+        prepare=lambda request: {"context": with_publisher(lambda publish: publish)},
+        approvals=decisions,
+    )
+    async with local_handler(executor, InMemoryTaskStore()) as handler:
+        order = await handler.on_message_send(request("Reserve"), ServerCallContext())
+        assert isinstance(order, Task) and order.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
+        print("Paused")
+        decisions.decide(order.id, approve=True)
+        # Resume once, then subscribe to get a task snapshot before incremental updates.
+        followup = request("Check decision", task_id=order.id)
+        followup.configuration.return_immediately = True
+        active = await handler.on_message_send(followup, ServerCallContext())
+        assert isinstance(active, Task)
+        lookup = GetTaskRequest(id=order.id)
+        try:
+            if active.status.state == TaskState.TASK_STATE_WORKING:
+                async for event in handler.on_subscribe_to_task(
+                    SubscribeToTaskRequest(id=order.id), ServerCallContext()
+                ):
+                    if isinstance(event, (Task, TaskStatusUpdateEvent)):
+                        print(TaskState.Name(event.status.state))
+                        for part in event.status.message.parts:
+                            print(part.text)
+        except UnsupportedOperationError:
+            # A fast tool may have completed before the subscription started.
+            result = await handler.on_get_task(lookup, ServerCallContext())
+            if result.status.state != TaskState.TASK_STATE_COMPLETED:
+                raise
+        else:
+            result = await handler.on_get_task(lookup, ServerCallContext())
+        assert result.status.state == TaskState.TASK_STATE_COMPLETED
+        print(get_artifact_text(result.artifacts[0]))
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
