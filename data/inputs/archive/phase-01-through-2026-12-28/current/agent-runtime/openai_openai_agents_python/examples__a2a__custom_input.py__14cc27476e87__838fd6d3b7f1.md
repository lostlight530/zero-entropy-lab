# openai/openai-agents-python · examples/a2a/custom_input.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/custom_input.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/custom_input.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `14cc27476e87411830b3e096093de531081cae85` |
| 摄取时间 | `2026-12-19T00:57:32.387033+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_custom_input_py` |

## 本次变化

- 新增行数 `48`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Turn an attached UTF-8 picking list into structured model input."""

import asyncio

from a2a.helpers import new_raw_message
from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import Message, Role, SendMessageRequest, Task, TaskState

from agents import Agent, RunConfig, TResponseInputItem
from agents.extensions.a2a import A2AExecutor
from agents.testing import ScriptedModel, assistant_message
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import local_handler


def picking_list(message: Message) -> list[TResponseInputItem]:
    (part,) = message.parts
    if part.media_type != "text/plain" or not part.raw:
        raise ValueError("Expected one text attachment")
    return [
        {"role": "user", "content": line} for line in part.raw.decode().splitlines() if line.strip()
    ]


async def main() -> None:
    model = ScriptedModel([[assistant_message("Both items are available.")]])
    executor = A2AExecutor(
        Agent(name="Inventory", model=model),
        input_mapper=picking_list,
        run_config=RunConfig(tracing_disabled=True),
    )
    message = new_raw_message(
        b"blue mugs\ngreen mugs", filename="order.txt", media_type="text/plain", role=Role.ROLE_USER
    )
    async with local_handler(executor, InMemoryTaskStore()) as handler:
        task = await handler.on_message_send(
            SendMessageRequest(message=message), ServerCallContext()
        )
        assert isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_COMPLETED
        assert model.last_call
        print(model.last_call.input)


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 14cc27476e87411830b3e096093de531081cae85

@@ -0,0 +1,48 @@

+"""Turn an attached UTF-8 picking list into structured model input."""
+
+import asyncio
+
+from a2a.helpers import new_raw_message
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import Message, Role, SendMessageRequest, Task, TaskState
+
+from agents import Agent, RunConfig, TResponseInputItem
+from agents.extensions.a2a import A2AExecutor
+from agents.testing import ScriptedModel, assistant_message
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import local_handler
+
+
+def picking_list(message: Message) -> list[TResponseInputItem]:
+    (part,) = message.parts
+    if part.media_type != "text/plain" or not part.raw:
+        raise ValueError("Expected one text attachment")
+    return [
+        {"role": "user", "content": line} for line in part.raw.decode().splitlines() if line.strip()
+    ]
+
+
+async def main() -> None:
+    model = ScriptedModel([[assistant_message("Both items are available.")]])
+    executor = A2AExecutor(
+        Agent(name="Inventory", model=model),
+        input_mapper=picking_list,
+        run_config=RunConfig(tracing_disabled=True),
+    )
+    message = new_raw_message(
+        b"blue mugs\ngreen mugs", filename="order.txt", media_type="text/plain", role=Role.ROLE_USER
+    )
+    async with local_handler(executor, InMemoryTaskStore()) as handler:
+        task = await handler.on_message_send(
+            SendMessageRequest(message=message), ServerCallContext()
+        )
+        assert isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_COMPLETED
+        assert model.last_call
+        print(model.last_call.input)
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
