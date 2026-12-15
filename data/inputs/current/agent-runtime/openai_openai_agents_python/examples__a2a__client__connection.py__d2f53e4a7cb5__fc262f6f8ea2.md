# openai/openai-agents-python · examples/a2a/client/connection.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/connection.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/connection.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `d2f53e4a7cb547ba082687c717d5d2ec428e256d` |
| 摄取时间 | `2026-12-15T15:50:26.000370+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_connection_py` |

## 本次变化

- 新增行数 `12`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Local demo configuration shared by the client examples."""

from agents.extensions.a2a import A2AClient

BASE_URL = "http://127.0.0.1:8754"


def warehouse() -> A2AClient:
    return A2AClient(
        rpc_url=f"{BASE_URL}/rpc",
        card_url=f"{BASE_URL}/.well-known/agent-card.json",
    )

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ d2f53e4a7cb547ba082687c717d5d2ec428e256d

@@ -0,0 +1,12 @@

+"""Local demo configuration shared by the client examples."""
+
+from agents.extensions.a2a import A2AClient
+
+BASE_URL = "http://127.0.0.1:8754"
+
+
+def warehouse() -> A2AClient:
+    return A2AClient(
+        rpc_url=f"{BASE_URL}/rpc",
+        card_url=f"{BASE_URL}/.well-known/agent-card.json",
+    )
```

</details>
