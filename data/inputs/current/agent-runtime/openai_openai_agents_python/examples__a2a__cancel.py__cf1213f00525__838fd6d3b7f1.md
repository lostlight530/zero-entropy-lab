# openai/openai-agents-python · examples/a2a/cancel.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/cancel.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/cancel.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `cf1213f00525e85b0f97e821b394b5aaed20bf05` |
| 摄取时间 | `2026-12-19T00:57:31.726345+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_cancel_py` |

## 本次变化

- 新增行数 `43`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Cancel a running task and observe the terminal event on its original stream."""

import asyncio

from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import CancelTaskRequest, TaskState, TaskStatusUpdateEvent

from agents import Agent, RunConfig
from agents.extensions.a2a import A2AExecutor
from agents.testing import ModelCall, ModelStep, ScriptedModel, assistant_message
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import local_handler, request


async def recount(call: ModelCall) -> ModelStep:
    # Simulate a long inventory check so we can cancel it while it is running.
    await asyncio.sleep(10)
    return ModelStep(output=[assistant_message("Recount finished.")])


async def main() -> None:
    model = ScriptedModel([ModelStep.respond(recount)])
    executor = A2AExecutor(
        Agent(name="Inventory", model=model), run_config=RunConfig(tracing_disabled=True)
    )
    async with local_handler(executor, InMemoryTaskStore()) as handler:
        async for event in handler.on_message_send_stream(
            request("Recount blue mugs."), ServerCallContext()
        ):
            if not isinstance(event, TaskStatusUpdateEvent):
                continue
            print(event.task_id, TaskState.Name(event.status.state))
            if event.status.state == TaskState.TASK_STATE_WORKING:
                await handler.on_cancel_task(
                    CancelTaskRequest(id=event.task_id), ServerCallContext()
                )


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ cf1213f00525e85b0f97e821b394b5aaed20bf05

@@ -0,0 +1,43 @@

+"""Cancel a running task and observe the terminal event on its original stream."""
+
+import asyncio
+
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import CancelTaskRequest, TaskState, TaskStatusUpdateEvent
+
+from agents import Agent, RunConfig
+from agents.extensions.a2a import A2AExecutor
+from agents.testing import ModelCall, ModelStep, ScriptedModel, assistant_message
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import local_handler, request
+
+
+async def recount(call: ModelCall) -> ModelStep:
+    # Simulate a long inventory check so we can cancel it while it is running.
+    await asyncio.sleep(10)
+    return ModelStep(output=[assistant_message("Recount finished.")])
+
+
+async def main() -> None:
+    model = ScriptedModel([ModelStep.respond(recount)])
+    executor = A2AExecutor(
+        Agent(name="Inventory", model=model), run_config=RunConfig(tracing_disabled=True)
+    )
+    async with local_handler(executor, InMemoryTaskStore()) as handler:
+        async for event in handler.on_message_send_stream(
+            request("Recount blue mugs."), ServerCallContext()
+        ):
+            if not isinstance(event, TaskStatusUpdateEvent):
+                continue
+            print(event.task_id, TaskState.Name(event.status.state))
+            if event.status.state == TaskState.TASK_STATE_WORKING:
+                await handler.on_cancel_task(
+                    CancelTaskRequest(id=event.task_id), ServerCallContext()
+                )
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
