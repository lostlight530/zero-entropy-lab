# openai/openai-agents-python · examples/a2a/client/direct.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/direct.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/direct.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `76404be2bc6118622fecc0bb734654bf7f29fdd3` |
| 摄取时间 | `2026-12-15T15:50:26.605255+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_direct_py` |

## 本次变化

- 新增行数 `17`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

import asyncio

from a2a.types import Message, TaskState

from .connection import warehouse


async def main() -> None:
    reply = await warehouse().send_message("blue mugs")
    if isinstance(reply, Message):
        print(reply.parts[0].text)
    else:
        print(TaskState.Name(reply.status.state))


if __name__ == "__main__":
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 76404be2bc6118622fecc0bb734654bf7f29fdd3

@@ -0,0 +1,17 @@

+import asyncio
+
+from a2a.types import Message, TaskState
+
+from .connection import warehouse
+
+
+async def main() -> None:
+    reply = await warehouse().send_message("blue mugs")
+    if isinstance(reply, Message):
+        print(reply.parts[0].text)
+    else:
+        print(TaskState.Name(reply.status.state))
+
+
+if __name__ == "__main__":
+    asyncio.run(main())
```

</details>
