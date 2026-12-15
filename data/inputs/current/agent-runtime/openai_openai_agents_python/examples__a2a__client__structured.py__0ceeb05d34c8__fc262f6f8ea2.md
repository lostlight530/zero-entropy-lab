# openai/openai-agents-python · examples/a2a/client/structured.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/structured.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/structured.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `0ceeb05d34c819f8f3ab4823e4db637e24e87d42` |
| 摄取时间 | `2026-12-15T15:50:29.666482+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_structured_py` |

## 本次变化

- 新增行数 `27`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

import asyncio

from a2a.types import Part, Task, TaskState
from google.protobuf.struct_pb2 import Value

from .connection import warehouse


async def main() -> None:
    client = warehouse()
    modes = ["application/json"]
    task = await client.send_message("select warehouse", accepted_output_modes=modes)
    if isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_INPUT_REQUIRED:
        answer = Value()
        answer.struct_value.update({"site": "east"})
        result = await client.continue_task(
            [Part(data=answer)],
            task_id=task.id,
            context_id=task.context_id,
            accepted_output_modes=modes,
        )
        if isinstance(result, Task) and result.status.state == TaskState.TASK_STATE_COMPLETED:
            print(result.artifacts[0].parts[0].data.struct_value["available"])


if __name__ == "__main__":
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 0ceeb05d34c819f8f3ab4823e4db637e24e87d42

@@ -0,0 +1,27 @@

+import asyncio
+
+from a2a.types import Part, Task, TaskState
+from google.protobuf.struct_pb2 import Value
+
+from .connection import warehouse
+
+
+async def main() -> None:
+    client = warehouse()
+    modes = ["application/json"]
+    task = await client.send_message("select warehouse", accepted_output_modes=modes)
+    if isinstance(task, Task) and task.status.state == TaskState.TASK_STATE_INPUT_REQUIRED:
+        answer = Value()
+        answer.struct_value.update({"site": "east"})
+        result = await client.continue_task(
+            [Part(data=answer)],
+            task_id=task.id,
+            context_id=task.context_id,
+            accepted_output_modes=modes,
+        )
+        if isinstance(result, Task) and result.status.state == TaskState.TASK_STATE_COMPLETED:
+            print(result.artifacts[0].parts[0].data.struct_value["available"])
+
+
+if __name__ == "__main__":
+    asyncio.run(main())
```

</details>
