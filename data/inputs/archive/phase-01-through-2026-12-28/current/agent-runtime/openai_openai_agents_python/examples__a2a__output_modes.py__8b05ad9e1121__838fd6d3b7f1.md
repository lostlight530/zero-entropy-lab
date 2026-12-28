# openai/openai-agents-python · examples/a2a/output_modes.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/output_modes.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/output_modes.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `8b05ad9e1121c16d532833f4b581df1491d5a395` |
| 摄取时间 | `2026-12-19T00:57:33.430542+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_output_modes_py` |

## 本次变化

- 新增行数 `38`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Ask for two different representations of the same structured response."""

import asyncio

from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import Task, TaskState
from pydantic import BaseModel

from agents import Agent, RunConfig
from agents.extensions.a2a import A2AExecutor
from agents.testing import ScriptedModel, assistant_message
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import local_handler, request


class Stock(BaseModel):
    count: int


async def main() -> None:
    model = ScriptedModel([[assistant_message('{"count":7}')] for _ in range(2)])
    agent = Agent(name="Inventory", model=model, output_type=Stock)
    executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True))
    async with local_handler(executor, InMemoryTaskStore()) as handler:
        for mode in ("text/plain", "application/json"):
            query = request("Count blue mugs")
            query.configuration.accepted_output_modes.append(mode)
            task = await handler.on_message_send(query, ServerCallContext())
            assert isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_COMPLETED
            part = task.artifacts[0].parts[0]
            print(part.media_type, "text" if part.HasField("text") else "data")


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 8b05ad9e1121c16d532833f4b581df1491d5a395

@@ -0,0 +1,38 @@

+"""Ask for two different representations of the same structured response."""
+
+import asyncio
+
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import Task, TaskState
+from pydantic import BaseModel
+
+from agents import Agent, RunConfig
+from agents.extensions.a2a import A2AExecutor
+from agents.testing import ScriptedModel, assistant_message
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import local_handler, request
+
+
+class Stock(BaseModel):
+    count: int
+
+
+async def main() -> None:
+    model = ScriptedModel([[assistant_message('{"count":7}')] for _ in range(2)])
+    agent = Agent(name="Inventory", model=model, output_type=Stock)
+    executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True))
+    async with local_handler(executor, InMemoryTaskStore()) as handler:
+        for mode in ("text/plain", "application/json"):
+            query = request("Count blue mugs")
+            query.configuration.accepted_output_modes.append(mode)
+            task = await handler.on_message_send(query, ServerCallContext())
+            assert isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_COMPLETED
+            part = task.artifacts[0].parts[0]
+            print(part.media_type, "text" if part.HasField("text") else "data")
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
