# openai/openai-agents-python · examples/a2a/client/discovery.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/discovery.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/discovery.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `3d2ec1ae11c1436e5d51a0bd9b6d50df9ed3313c` |
| 摄取时间 | `2026-12-15T15:50:26.900548+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_discovery_py` |

## 本次变化

- 新增行数 `21`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

import asyncio

from a2a.types import Message

from agents.extensions.a2a import A2AClient

from .connection import BASE_URL, warehouse


async def main() -> None:
    card = await warehouse().discover()
    if any(skill.id == "stock" for skill in card.skills):
        # Keep the RPC destination in trusted application configuration.
        client = A2AClient(rpc_url=f"{BASE_URL}/rpc", card=card)
        reply = await client.send_message("green mugs")
        if isinstance(reply, Message):
            print("Green mugs:", reply.parts[0].text)


if __name__ == "__main__":
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 3d2ec1ae11c1436e5d51a0bd9b6d50df9ed3313c

@@ -0,0 +1,21 @@

+import asyncio
+
+from a2a.types import Message
+
+from agents.extensions.a2a import A2AClient
+
+from .connection import BASE_URL, warehouse
+
+
+async def main() -> None:
+    card = await warehouse().discover()
+    if any(skill.id == "stock" for skill in card.skills):
+        # Keep the RPC destination in trusted application configuration.
+        client = A2AClient(rpc_url=f"{BASE_URL}/rpc", card=card)
+        reply = await client.send_message("green mugs")
+        if isinstance(reply, Message):
+            print("Green mugs:", reply.parts[0].text)
+
+
+if __name__ == "__main__":
+    asyncio.run(main())
```

</details>
