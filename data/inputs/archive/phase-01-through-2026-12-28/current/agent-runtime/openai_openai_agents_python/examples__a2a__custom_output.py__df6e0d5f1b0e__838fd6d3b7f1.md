# openai/openai-agents-python · examples/a2a/custom_output.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/custom_output.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/custom_output.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `df6e0d5f1b0e82eb5ba887471cf72d39d3ddd8e9` |
| 摄取时间 | `2026-12-19T00:57:32.734516+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_custom_output_py` |

## 本次变化

- 新增行数 `55`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Publish two client-facing artifacts from one structured result."""

import asyncio

from a2a.helpers import get_artifact_text, get_data_parts, new_data_artifact, new_text_artifact
from a2a.server.agent_execution import RequestContext
from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import Artifact, Task, TaskState
from pydantic import BaseModel

from agents import Agent, RunConfig, RunResult
from agents.extensions.a2a import A2AExecutor
from agents.testing import ScriptedModel, assistant_message
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import local_handler, request


class Stock(BaseModel):
    available: int
    shelf: str


def render_summary(count: int) -> str:
    return f"{count} available"


async def public_stock(result: RunResult, request: RequestContext) -> list[Artifact]:
    stock = result.final_output_as(Stock)
    # Render the report off the event loop, keeping the shelf location private.
    summary = await asyncio.to_thread(render_summary, stock.available)
    return [
        new_text_artifact("Summary", summary, media_type="text/plain"),
        new_data_artifact("Stock", {"available": stock.available}, media_type="application/json"),
    ]


async def main() -> None:
    model = ScriptedModel([[assistant_message('{"available":7,"shelf":"A4"}')]])
    agent = Agent(name="Inventory", model=model, output_type=Stock)
    executor = A2AExecutor(
        agent, output_mapper=public_stock, run_config=RunConfig(tracing_disabled=True)
    )
    async with local_handler(executor, InMemoryTaskStore()) as handler:
        task = await handler.on_message_send(request("Check blue mugs"), ServerCallContext())
        assert isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_COMPLETED
        summary, data = task.artifacts
        print(get_artifact_text(summary))
        print(get_data_parts(data.parts)[0])


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ df6e0d5f1b0e82eb5ba887471cf72d39d3ddd8e9

@@ -0,0 +1,55 @@

+"""Publish two client-facing artifacts from one structured result."""
+
+import asyncio
+
+from a2a.helpers import get_artifact_text, get_data_parts, new_data_artifact, new_text_artifact
+from a2a.server.agent_execution import RequestContext
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import Artifact, Task, TaskState
+from pydantic import BaseModel
+
+from agents import Agent, RunConfig, RunResult
+from agents.extensions.a2a import A2AExecutor
+from agents.testing import ScriptedModel, assistant_message
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import local_handler, request
+
+
+class Stock(BaseModel):
+    available: int
+    shelf: str
+
+
+def render_summary(count: int) -> str:
+    return f"{count} available"
+
+
+async def public_stock(result: RunResult, request: RequestContext) -> list[Artifact]:
+    stock = result.final_output_as(Stock)
+    # Render the report off the event loop, keeping the shelf location private.
+    summary = await asyncio.to_thread(render_summary, stock.available)
+    return [
+        new_text_artifact("Summary", summary, media_type="text/plain"),
+        new_data_artifact("Stock", {"available": stock.available}, media_type="application/json"),
+    ]
+
+
+async def main() -> None:
+    model = ScriptedModel([[assistant_message('{"available":7,"shelf":"A4"}')]])
+    agent = Agent(name="Inventory", model=model, output_type=Stock)
+    executor = A2AExecutor(
+        agent, output_mapper=public_stock, run_config=RunConfig(tracing_disabled=True)
+    )
+    async with local_handler(executor, InMemoryTaskStore()) as handler:
+        task = await handler.on_message_send(request("Check blue mugs"), ServerCallContext())
+        assert isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_COMPLETED
+        summary, data = task.artifacts
+        print(get_artifact_text(summary))
+        print(get_data_parts(data.parts)[0])
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
