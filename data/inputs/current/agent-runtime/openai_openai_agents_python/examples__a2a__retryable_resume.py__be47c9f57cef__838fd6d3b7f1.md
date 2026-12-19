# openai/openai-agents-python · examples/a2a/retryable_resume.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/retryable_resume.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/retryable_resume.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `be47c9f57cef2eb368c4720ca4655fb78dd0f46f` |
| 摄取时间 | `2026-12-19T00:57:34.451784+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_retryable_resume_py` |

## 本次变化

- 新增行数 `61`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Retry an approval lookup that failed before consuming the decision."""

import asyncio
from typing import Any

from a2a.helpers import get_artifact_text, get_message_text
from a2a.server.agent_execution import RequestContext
from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import Task, TaskState

from agents import Agent, RunConfig, RunState
from agents.extensions.a2a import A2AExecutor, A2ARetryableResumeError
from agents.testing import ScriptedModel, function_call
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import LocalApprovals, local_handler, request, reserve


class Approvals(LocalApprovals):
    available = False

    async def claim(self, request: RequestContext) -> RunState[Any, Any] | None:
        if not self.available:
            # The store is offline. No claim was attempted.
            raise A2ARetryableResumeError("Decision store unavailable")
        return await super().claim(request)


async def main() -> None:
    model = ScriptedModel([[function_call("reserve", {"quantity": 2}, call_id="order")]])
    agent = Agent(
        name="Inventory", model=model, tools=[reserve], tool_use_behavior="stop_on_first_tool"
    )
    decisions = Approvals(agent)
    executor = A2AExecutor(agent, approvals=decisions, run_config=RunConfig(tracing_disabled=True))
    async with local_handler(executor, InMemoryTaskStore()) as handler:
        order = await handler.on_message_send(request("Reserve two mugs"), ServerCallContext())
        assert isinstance(order, Task) and order.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
        decisions.decide(order.id, approve=True)

        waiting = await handler.on_message_send(
            request("Check", task_id=order.id), ServerCallContext()
        )
        assert (
            isinstance(waiting, Task)
            and waiting.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
        )
        print(get_message_text(waiting.status.message))

        decisions.available = True
        done = await handler.on_message_send(
            request("Check again", task_id=order.id), ServerCallContext()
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

+++ be47c9f57cef2eb368c4720ca4655fb78dd0f46f

@@ -0,0 +1,61 @@

+"""Retry an approval lookup that failed before consuming the decision."""
+
+import asyncio
+from typing import Any
+
+from a2a.helpers import get_artifact_text, get_message_text
+from a2a.server.agent_execution import RequestContext
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import Task, TaskState
+
+from agents import Agent, RunConfig, RunState
+from agents.extensions.a2a import A2AExecutor, A2ARetryableResumeError
+from agents.testing import ScriptedModel, function_call
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import LocalApprovals, local_handler, request, reserve
+
+
+class Approvals(LocalApprovals):
+    available = False
+
+    async def claim(self, request: RequestContext) -> RunState[Any, Any] | None:
+        if not self.available:
+            # The store is offline. No claim was attempted.
+            raise A2ARetryableResumeError("Decision store unavailable")
+        return await super().claim(request)
+
+
+async def main() -> None:
+    model = ScriptedModel([[function_call("reserve", {"quantity": 2}, call_id="order")]])
+    agent = Agent(
+        name="Inventory", model=model, tools=[reserve], tool_use_behavior="stop_on_first_tool"
+    )
+    decisions = Approvals(agent)
+    executor = A2AExecutor(agent, approvals=decisions, run_config=RunConfig(tracing_disabled=True))
+    async with local_handler(executor, InMemoryTaskStore()) as handler:
+        order = await handler.on_message_send(request("Reserve two mugs"), ServerCallContext())
+        assert isinstance(order, Task) and order.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
+        decisions.decide(order.id, approve=True)
+
+        waiting = await handler.on_message_send(
+            request("Check", task_id=order.id), ServerCallContext()
+        )
+        assert (
+            isinstance(waiting, Task)
+            and waiting.status.state == TaskState.TASK_STATE_INPUT_REQUIRED
+        )
+        print(get_message_text(waiting.status.message))
+
+        decisions.available = True
+        done = await handler.on_message_send(
+            request("Check again", task_id=order.id), ServerCallContext()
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
