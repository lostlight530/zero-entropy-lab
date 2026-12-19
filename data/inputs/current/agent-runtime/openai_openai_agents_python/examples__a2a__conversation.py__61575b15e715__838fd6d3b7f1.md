# openai/openai-agents-python · examples/a2a/conversation.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/conversation.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/conversation.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `61575b15e715dbbf43673bd8f8d04655bed4772d` |
| 摄取时间 | `2026-12-19T00:57:32.078697+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_conversation_py` |

## 本次变化

- 新增行数 `66`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Start a second task in the same conversation and reuse its SDK session."""

import asyncio

from a2a.helpers.proto_helpers import get_artifact_text, new_data_message, new_text_message
from a2a.server.agent_execution import RequestContext
from a2a.server.context import ServerCallContext
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import Role, SendMessageRequest, Task, TaskState

from agents import Agent, RunConfig, SQLiteSession
from agents.extensions.a2a import A2AExecutor, A2ARunOptions
from agents.testing import ModelCall, ModelStep, ScriptedModel, assistant_message
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.demo import local_handler


async def main() -> None:
    sessions: dict[str, SQLiteSession] = {}

    async def session_for(request: RequestContext) -> A2ARunOptions[None]:
        assert request.context_id
        if request.context_id not in sessions:
            sessions[request.context_id] = SQLiteSession(request.context_id)
        return {"session": sessions[request.context_id]}

    def recall(call: ModelCall) -> ModelStep:
        # Read the first turn from the actual model input assembled by the session.
        return ModelStep(output=[assistant_message(f"You asked about {call.input[0]['content']}")])

    model = ScriptedModel([[assistant_message("Seven available.")], ModelStep.respond(recall)])
    agent = Agent(name="Inventory", model=model)

    executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True), prepare=session_for)
    try:
        async with local_handler(executor, InMemoryTaskStore()) as handler:
            first = await handler.on_message_send(
                SendMessageRequest(
                    message=new_data_message({"product": "blue mugs"}, role=Role.ROLE_USER)
                ),
                ServerCallContext(),
            )
            assert isinstance(first, Task) and first.status.state == TaskState.TASK_STATE_COMPLETED
            print(get_artifact_text(first.artifacts[0]))
            second = await handler.on_message_send(
                SendMessageRequest(
                    message=new_text_message(
                        "Which item?", role=Role.ROLE_USER, context_id=first.context_id
                    )
                ),
                ServerCallContext(),
            )
            assert (
                isinstance(second, Task) and second.status.state == TaskState.TASK_STATE_COMPLETED
            )
            assert second.id != first.id
            print(get_artifact_text(second.artifacts[0]))
    finally:
        for session in sessions.values():
            session.close()


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 61575b15e715dbbf43673bd8f8d04655bed4772d

@@ -0,0 +1,66 @@

+"""Start a second task in the same conversation and reuse its SDK session."""
+
+import asyncio
+
+from a2a.helpers.proto_helpers import get_artifact_text, new_data_message, new_text_message
+from a2a.server.agent_execution import RequestContext
+from a2a.server.context import ServerCallContext
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import Role, SendMessageRequest, Task, TaskState
+
+from agents import Agent, RunConfig, SQLiteSession
+from agents.extensions.a2a import A2AExecutor, A2ARunOptions
+from agents.testing import ModelCall, ModelStep, ScriptedModel, assistant_message
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.demo import local_handler
+
+
+async def main() -> None:
+    sessions: dict[str, SQLiteSession] = {}
+
+    async def session_for(request: RequestContext) -> A2ARunOptions[None]:
+        assert request.context_id
+        if request.context_id not in sessions:
+            sessions[request.context_id] = SQLiteSession(request.context_id)
+        return {"session": sessions[request.context_id]}
+
+    def recall(call: ModelCall) -> ModelStep:
+        # Read the first turn from the actual model input assembled by the session.
+        return ModelStep(output=[assistant_message(f"You asked about {call.input[0]['content']}")])
+
+    model = ScriptedModel([[assistant_message("Seven available.")], ModelStep.respond(recall)])
+    agent = Agent(name="Inventory", model=model)
+
+    executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True), prepare=session_for)
+    try:
+        async with local_handler(executor, InMemoryTaskStore()) as handler:
+            first = await handler.on_message_send(
+                SendMessageRequest(
+                    message=new_data_message({"product": "blue mugs"}, role=Role.ROLE_USER)
+                ),
+                ServerCallContext(),
+            )
+            assert isinstance(first, Task) and first.status.state == TaskState.TASK_STATE_COMPLETED
+            print(get_artifact_text(first.artifacts[0]))
+            second = await handler.on_message_send(
+                SendMessageRequest(
+                    message=new_text_message(
+                        "Which item?", role=Role.ROLE_USER, context_id=first.context_id
+                    )
+                ),
+                ServerCallContext(),
+            )
+            assert (
+                isinstance(second, Task) and second.status.state == TaskState.TASK_STATE_COMPLETED
+            )
+            assert second.id != first.id
+            print(get_artifact_text(second.artifacts[0]))
+    finally:
+        for session in sessions.values():
+            session.close()
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
