# openai/openai-agents-python · examples/a2a/client/reconcile.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/reconcile.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/reconcile.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `cb78160afbf511dd3f4bd0efdf5794c36577fc38` |
| 摄取时间 | `2026-12-15T15:50:28.476922+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_reconcile_py` |

## 本次变化

- 新增行数 `42`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

import asyncio
import json

import httpx2
from a2a.types import Task, TaskState

from agents.extensions.a2a import A2AClient, A2AError

from .connection import BASE_URL, warehouse


async def lose_cancel_reply(response: httpx2.Response) -> None:
    # Simulate a read failure after the demo peer has accepted the cancellation.
    if json.loads(response.request.content)["method"] == "CancelTask":
        await response.aclose()
        raise httpx2.ReadError("Lost the cancellation reply")


async def main() -> None:
    client = warehouse()
    task = await client.send_message("recount", return_immediately=True)
    if not isinstance(task, Task):
        return

    async with httpx2.AsyncClient(
        event_hooks={"response": [lose_cancel_reply]}, trust_env=False
    ) as http:
        worker = A2AClient(
            rpc_url=f"{BASE_URL}/rpc", card=await client.discover(), http_client=http
        )
        try:
            current = await worker.cancel_task(task.id, context_id=task.context_id)
        except A2AError as error:
            if not error.outcome_unknown:
                raise
            print("Outcome unknown:", error.reason)
            current = await client.refresh_task(task)
        print("Observed:", TaskState.Name(current.status.state))


if __name__ == "__main__":
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ cb78160afbf511dd3f4bd0efdf5794c36577fc38

@@ -0,0 +1,42 @@

+import asyncio
+import json
+
+import httpx2
+from a2a.types import Task, TaskState
+
+from agents.extensions.a2a import A2AClient, A2AError
+
+from .connection import BASE_URL, warehouse
+
+
+async def lose_cancel_reply(response: httpx2.Response) -> None:
+    # Simulate a read failure after the demo peer has accepted the cancellation.
+    if json.loads(response.request.content)["method"] == "CancelTask":
+        await response.aclose()
+        raise httpx2.ReadError("Lost the cancellation reply")
+
+
+async def main() -> None:
+    client = warehouse()
+    task = await client.send_message("recount", return_immediately=True)
+    if not isinstance(task, Task):
+        return
+
+    async with httpx2.AsyncClient(
+        event_hooks={"response": [lose_cancel_reply]}, trust_env=False
+    ) as http:
+        worker = A2AClient(
+            rpc_url=f"{BASE_URL}/rpc", card=await client.discover(), http_client=http
+        )
+        try:
+            current = await worker.cancel_task(task.id, context_id=task.context_id)
+        except A2AError as error:
+            if not error.outcome_unknown:
+                raise
+            print("Outcome unknown:", error.reason)
+            current = await client.refresh_task(task)
+        print("Observed:", TaskState.Name(current.status.state))
+
+
+if __name__ == "__main__":
+    asyncio.run(main())
```

</details>
