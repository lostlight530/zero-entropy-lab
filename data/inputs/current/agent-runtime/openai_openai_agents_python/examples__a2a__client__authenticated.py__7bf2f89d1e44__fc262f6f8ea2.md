# openai/openai-agents-python · examples/a2a/client/authenticated.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/authenticated.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/authenticated.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `7bf2f89d1e4429513f0e1a83458ca527c0d954d5` |
| 摄取时间 | `2026-12-15T15:50:25.378096+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_authenticated_py` |

## 本次变化

- 新增行数 `32`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

import asyncio

import httpx2
from a2a.types import Message

from agents.extensions.a2a import A2AClient, A2AError

from .connection import BASE_URL


async def main() -> None:
    url = f"{BASE_URL}/private/rpc"
    card = f"{BASE_URL}/private/card"
    try:
        await A2AClient(rpc_url=url, card_url=card).discover()
    except A2AError as error:
        if error.reason != "authorization":
            raise
        print("Anonymous discovery denied")

    async with (
        httpx2.AsyncClient(headers={"X-Demo-Role": "card-reader"}, trust_env=False) as cards,
        httpx2.AsyncClient(headers={"X-Demo-Role": "stock-reader"}, trust_env=False) as rpc,
    ):
        client = A2AClient(rpc_url=url, card_url=card, card_http_client=cards, http_client=rpc)
        reply = await client.send_message("blue mugs")
        if isinstance(reply, Message):
            print("Blue mugs:", reply.parts[0].text)


if __name__ == "__main__":
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 7bf2f89d1e4429513f0e1a83458ca527c0d954d5

@@ -0,0 +1,32 @@

+import asyncio
+
+import httpx2
+from a2a.types import Message
+
+from agents.extensions.a2a import A2AClient, A2AError
+
+from .connection import BASE_URL
+
+
+async def main() -> None:
+    url = f"{BASE_URL}/private/rpc"
+    card = f"{BASE_URL}/private/card"
+    try:
+        await A2AClient(rpc_url=url, card_url=card).discover()
+    except A2AError as error:
+        if error.reason != "authorization":
+            raise
+        print("Anonymous discovery denied")
+
+    async with (
+        httpx2.AsyncClient(headers={"X-Demo-Role": "card-reader"}, trust_env=False) as cards,
+        httpx2.AsyncClient(headers={"X-Demo-Role": "stock-reader"}, trust_env=False) as rpc,
+    ):
+        client = A2AClient(rpc_url=url, card_url=card, card_http_client=cards, http_client=rpc)
+        reply = await client.send_message("blue mugs")
+        if isinstance(reply, Message):
+            print("Blue mugs:", reply.parts[0].text)
+
+
+if __name__ == "__main__":
+    asyncio.run(main())
```

</details>
