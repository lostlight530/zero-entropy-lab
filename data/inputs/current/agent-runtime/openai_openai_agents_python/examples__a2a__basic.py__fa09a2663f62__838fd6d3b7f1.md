# openai/openai-agents-python · examples/a2a/basic.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/basic.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/basic.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `fa09a2663f62b624b0695e2adcbc04090af80e02` |
| 摄取时间 | `2026-12-19T00:57:31.397087+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_basic_py` |

## 本次变化

- 新增行数 `31`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Send one request to a local agent using the official A2A handler."""

import asyncio

from a2a.helpers import get_artifact_text
from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import Task, TaskState

from agents import Agent, RunConfig
from agents.extensions.a2a import A2AExecutor
from agents.testing import ScriptedModel, assistant_message
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import local_handler, request


async def main() -> None:
    model = ScriptedModel([[assistant_message("Seven blue mugs available.")]])
    agent = Agent(name="Inventory", model=model)
    executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True))

    async with local_handler(executor, InMemoryTaskStore()) as handler:
        task = await handler.on_message_send(request("Check blue mugs"), ServerCallContext())
        assert isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_COMPLETED
        print(get_artifact_text(task.artifacts[0]))


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ fa09a2663f62b624b0695e2adcbc04090af80e02

@@ -0,0 +1,31 @@

+"""Send one request to a local agent using the official A2A handler."""
+
+import asyncio
+
+from a2a.helpers import get_artifact_text
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import Task, TaskState
+
+from agents import Agent, RunConfig
+from agents.extensions.a2a import A2AExecutor
+from agents.testing import ScriptedModel, assistant_message
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import local_handler, request
+
+
+async def main() -> None:
+    model = ScriptedModel([[assistant_message("Seven blue mugs available.")]])
+    agent = Agent(name="Inventory", model=model)
+    executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True))
+
+    async with local_handler(executor, InMemoryTaskStore()) as handler:
+        task = await handler.on_message_send(request("Check blue mugs"), ServerCallContext())
+        assert isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_COMPLETED
+        print(get_artifact_text(task.artifacts[0]))
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
