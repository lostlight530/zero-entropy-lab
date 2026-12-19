# openai/openai-agents-python · examples/a2a/progress.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/progress.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/progress.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `5226506ac7be9d706553e3ecd88471c05c285496` |
| 摄取时间 | `2026-12-19T00:57:33.769641+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_progress_py` |

## 本次变化

- 新增行数 `71`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Report tool progress using run hooks without changing the tool."""

import asyncio

from a2a.helpers import get_artifact_text, get_message_text, new_text_artifact
from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import TaskArtifactUpdateEvent, TaskState, TaskStatusUpdateEvent

from agents import Agent, RunConfig, RunContextWrapper, RunHooks, Tool
from agents.decorators import tool
from agents.extensions.a2a import A2AExecutor, A2APublisher, with_publisher
from agents.testing import ScriptedModel, assistant_message, function_call
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import local_handler, request


@tool
async def lookup() -> str:
    return "Seven mugs on shelf A4"


class Progress(RunHooks[None]):
    def __init__(self, publish: A2APublisher):
        self.publish = publish

    async def on_tool_start(
        self, context: RunContextWrapper[None], agent: Agent[None], tool: Tool
    ) -> None:
        await self.publish("Checking stock")

    async def on_tool_end(
        self,
        context: RunContextWrapper[None],
        agent: Agent[None],
        tool: Tool,
        result: object,
    ) -> None:
        await self.publish(new_text_artifact("Receipt", "Stock check performed"))


async def show_updates(executor: A2AExecutor, text: str) -> None:
    """Display the public event stream from an in-memory A2A service."""
    async with local_handler(executor, InMemoryTaskStore()) as handler:
        async for event in handler.on_message_send_stream(request(text), ServerCallContext()):
            if isinstance(event, TaskStatusUpdateEvent):
                print(TaskState.Name(event.status.state), get_message_text(event.status.message))
                if event.status.state == TaskState.TASK_STATE_FAILED:
                    raise RuntimeError("Task failed")
            elif isinstance(event, TaskArtifactUpdateEvent):
                print(event.artifact.name, get_artifact_text(event.artifact))


async def main() -> None:
    model = ScriptedModel(
        [[function_call("lookup", {}, call_id="check")], [assistant_message("Seven available.")]]
    )
    agent = Agent[None](name="Inventory", model=model, tools=[lookup])

    executor = A2AExecutor(
        agent,
        run_config=RunConfig(tracing_disabled=True),
        prepare=lambda request: {"hooks": with_publisher(Progress)},
    )
    await show_updates(executor, "Check blue mugs")


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 5226506ac7be9d706553e3ecd88471c05c285496

@@ -0,0 +1,71 @@

+"""Report tool progress using run hooks without changing the tool."""
+
+import asyncio
+
+from a2a.helpers import get_artifact_text, get_message_text, new_text_artifact
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import TaskArtifactUpdateEvent, TaskState, TaskStatusUpdateEvent
+
+from agents import Agent, RunConfig, RunContextWrapper, RunHooks, Tool
+from agents.decorators import tool
+from agents.extensions.a2a import A2AExecutor, A2APublisher, with_publisher
+from agents.testing import ScriptedModel, assistant_message, function_call
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import local_handler, request
+
+
+@tool
+async def lookup() -> str:
+    return "Seven mugs on shelf A4"
+
+
+class Progress(RunHooks[None]):
+    def __init__(self, publish: A2APublisher):
+        self.publish = publish
+
+    async def on_tool_start(
+        self, context: RunContextWrapper[None], agent: Agent[None], tool: Tool
+    ) -> None:
+        await self.publish("Checking stock")
+
+    async def on_tool_end(
+        self,
+        context: RunContextWrapper[None],
+        agent: Agent[None],
+        tool: Tool,
+        result: object,
+    ) -> None:
+        await self.publish(new_text_artifact("Receipt", "Stock check performed"))
+
+
+async def show_updates(executor: A2AExecutor, text: str) -> None:
+    """Display the public event stream from an in-memory A2A service."""
+    async with local_handler(executor, InMemoryTaskStore()) as handler:
+        async for event in handler.on_message_send_stream(request(text), ServerCallContext()):
+            if isinstance(event, TaskStatusUpdateEvent):
+                print(TaskState.Name(event.status.state), get_message_text(event.status.message))
+                if event.status.state == TaskState.TASK_STATE_FAILED:
+                    raise RuntimeError("Task failed")
+            elif isinstance(event, TaskArtifactUpdateEvent):
+                print(event.artifact.name, get_artifact_text(event.artifact))
+
+
+async def main() -> None:
+    model = ScriptedModel(
+        [[function_call("lookup", {}, call_id="check")], [assistant_message("Seven available.")]]
+    )
+    agent = Agent[None](name="Inventory", model=model, tools=[lookup])
+
+    executor = A2AExecutor(
+        agent,
+        run_config=RunConfig(tracing_disabled=True),
+        prepare=lambda request: {"hooks": with_publisher(Progress)},
+    )
+    await show_updates(executor, "Check blue mugs")
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
