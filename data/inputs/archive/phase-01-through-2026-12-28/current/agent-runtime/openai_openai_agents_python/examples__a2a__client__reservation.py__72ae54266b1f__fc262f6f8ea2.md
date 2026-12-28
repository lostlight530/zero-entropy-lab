# openai/openai-agents-python · examples/a2a/client/reservation.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/reservation.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/reservation.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `72ae54266b1fbdce84bfe82e6e667cc63121a8c5` |
| 摄取时间 | `2026-12-15T15:50:28.755658+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_reservation_py` |

## 本次变化

- 新增行数 `71`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Confirm a prepared reservation once and reconcile a lost reply."""

import argparse
import asyncio
import json

import httpx2
from a2a.types import Task, TaskState

from agents import Agent, ModelSettings, RunConfig, Runner
from agents.decorators import tool
from agents.extensions.a2a import A2AClient, A2AError

from .connection import BASE_URL, warehouse


async def lose_confirmation(response: httpx2.Response) -> None:
    # Drop only the confirmation reply, after the warehouse has processed the request.
    if json.loads(response.request.content)["method"] == "SendMessage":
        await response.aclose()
        raise httpx2.ReadError("Lost confirmation")


async def main(lose_reply: bool) -> None:
    client = warehouse()
    pending = await client.send_message("prepare reservation")
    if not isinstance(pending, Task) or pending.status.state != TaskState.TASK_STATE_INPUT_REQUIRED:
        raise RuntimeError("Expected a reservation awaiting confirmation")

    # A production app would persist these IDs with the authorized user's order before confirming.
    task_id, context_id = pending.id, pending.context_id
    async with httpx2.AsyncClient(
        trust_env=False, event_hooks={"response": [lose_confirmation] if lose_reply else []}
    ) as http:
        worker = A2AClient(
            rpc_url=f"{BASE_URL}/rpc", card=await client.discover(), http_client=http
        )

        @tool(failure_error_function=None)
        async def confirm_reservation() -> str:
            """Confirm the one blue mug reservation selected by the application."""
            result = await worker.continue_task("confirm", task_id=task_id, context_id=context_id)
            if isinstance(result, Task) and result.status.state == TaskState.TASK_STATE_COMPLETED:
                return "Reservation confirmed"
            return "Check the order before taking further action"

        agent = Agent(
            name="Buyer",
            model="gpt-6.2-sol",
            tools=[confirm_reservation],
            model_settings=ModelSettings(tool_choice="required", parallel_tool_calls=False),
            tool_use_behavior="stop_on_first_tool",
        )
        try:
            run = await Runner.run(
                agent, "Confirm my reservation.", run_config=RunConfig(tracing_disabled=True)
            )
        except A2AError as error:
            if not error.outcome_unknown:
                raise
            print("Confirmation outcome unknown. Checking the original task.")
            current = await client.get_task(task_id, context_id=context_id)
            print("Observed:", TaskState.Name(current.status.state))
        else:
            print(run.final_output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lose-reply", action="store_true")
    asyncio.run(main(parser.parse_args().lose_reply))

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 72ae54266b1fbdce84bfe82e6e667cc63121a8c5

@@ -0,0 +1,71 @@

+"""Confirm a prepared reservation once and reconcile a lost reply."""
+
+import argparse
+import asyncio
+import json
+
+import httpx2
+from a2a.types import Task, TaskState
+
+from agents import Agent, ModelSettings, RunConfig, Runner
+from agents.decorators import tool
+from agents.extensions.a2a import A2AClient, A2AError
+
+from .connection import BASE_URL, warehouse
+
+
+async def lose_confirmation(response: httpx2.Response) -> None:
+    # Drop only the confirmation reply, after the warehouse has processed the request.
+    if json.loads(response.request.content)["method"] == "SendMessage":
+        await response.aclose()
+        raise httpx2.ReadError("Lost confirmation")
+
+
+async def main(lose_reply: bool) -> None:
+    client = warehouse()
+    pending = await client.send_message("prepare reservation")
+    if not isinstance(pending, Task) or pending.status.state != TaskState.TASK_STATE_INPUT_REQUIRED:
+        raise RuntimeError("Expected a reservation awaiting confirmation")
+
+    # A production app would persist these IDs with the authorized user's order before confirming.
+    task_id, context_id = pending.id, pending.context_id
+    async with httpx2.AsyncClient(
+        trust_env=False, event_hooks={"response": [lose_confirmation] if lose_reply else []}
+    ) as http:
+        worker = A2AClient(
+            rpc_url=f"{BASE_URL}/rpc", card=await client.discover(), http_client=http
+        )
+
+        @tool(failure_error_function=None)
+        async def confirm_reservation() -> str:
+            """Confirm the one blue mug reservation selected by the application."""
+            result = await worker.continue_task("confirm", task_id=task_id, context_id=context_id)
+            if isinstance(result, Task) and result.status.state == TaskState.TASK_STATE_COMPLETED:
+                return "Reservation confirmed"
+            return "Check the order before taking further action"
+
+        agent = Agent(
+            name="Buyer",
+            model="gpt-6.2-sol",
+            tools=[confirm_reservation],
+            model_settings=ModelSettings(tool_choice="required", parallel_tool_calls=False),
+            tool_use_behavior="stop_on_first_tool",
+        )
+        try:
+            run = await Runner.run(
+                agent, "Confirm my reservation.", run_config=RunConfig(tracing_disabled=True)
+            )
+        except A2AError as error:
+            if not error.outcome_unknown:
+                raise
+            print("Confirmation outcome unknown. Checking the original task.")
+            current = await client.get_task(task_id, context_id=context_id)
+            print("Observed:", TaskState.Name(current.status.state))
+        else:
+            print(run.final_output)
+
+
+if __name__ == "__main__":
+    parser = argparse.ArgumentParser(description=__doc__)
+    parser.add_argument("--lose-reply", action="store_true")
+    asyncio.run(main(parser.parse_args().lose_reply))
```

</details>
