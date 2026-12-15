# openai/openai-agents-python · examples/a2a/client/live_server.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/live_server.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/live_server.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `34d9a63fbac3d5001e5c3c9ba0e076786d9151b2` |
| 摄取时间 | `2026-12-15T15:50:27.530811+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_live_server_py` |

## 本次变化

- 新增行数 `69`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Run with an Agents SDK installation that provides A2AExecutor."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import uvicorn
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import AgentCapabilities, AgentCard, AgentInterface, AgentSkill
from pydantic import BaseModel
from starlette.applications import Starlette

from agents import Agent, RunConfig
from agents.extensions import a2a


class Stock(BaseModel):
    available: int


def create_app() -> Starlette:
    executor = getattr(a2a, "A2AExecutor", None)
    if executor is None:
        raise RuntimeError(
            "Start this server with the SDK that includes A2AExecutor. See README.md."
        )

    card = AgentCard(
        name="Stock desk",
        description="Report blue mug inventory.",
        version="1",
        capabilities=AgentCapabilities(),
        default_input_modes=["text/plain"],
        default_output_modes=["application/json"],
        skills=[AgentSkill(id="stock", name="Inventory", description="Count mugs", tags=["stock"])],
        supported_interfaces=[
            AgentInterface(
                url="http://127.0.0.1:8755/rpc", protocol_binding="JSONRPC", protocol_version="1.0"
            )
        ],
    )
    worker = Agent(
        name="Stock desk",
        model="gpt-6.2-sol",
        instructions="Report the available stock. Our warehouse has seven blue mugs.",
        output_type=Stock,
    )
    handler = DefaultRequestHandler(
        agent_executor=executor(worker, run_config=RunConfig(tracing_disabled=True)),
        task_store=InMemoryTaskStore(),
        agent_card=card,
    )

    @asynccontextmanager
    async def lifespan(app: Starlette) -> AsyncIterator[None]:
        try:
            yield
        finally:
            await handler.aclose()

    return Starlette(
        routes=[*create_agent_card_routes(card), *create_jsonrpc_routes(handler, "/rpc")],
        lifespan=lifespan,
    )


if __name__ == "__main__":
    uvicorn.run(create_app(), host="127.0.0.1", port=8755)

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 34d9a63fbac3d5001e5c3c9ba0e076786d9151b2

@@ -0,0 +1,69 @@

+"""Run with an Agents SDK installation that provides A2AExecutor."""
+
+from collections.abc import AsyncIterator
+from contextlib import asynccontextmanager
+
+import uvicorn
+from a2a.server.request_handlers import DefaultRequestHandler
+from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import AgentCapabilities, AgentCard, AgentInterface, AgentSkill
+from pydantic import BaseModel
+from starlette.applications import Starlette
+
+from agents import Agent, RunConfig
+from agents.extensions import a2a
+
+
+class Stock(BaseModel):
+    available: int
+
+
+def create_app() -> Starlette:
+    executor = getattr(a2a, "A2AExecutor", None)
+    if executor is None:
+        raise RuntimeError(
+            "Start this server with the SDK that includes A2AExecutor. See README.md."
+        )
+
+    card = AgentCard(
+        name="Stock desk",
+        description="Report blue mug inventory.",
+        version="1",
+        capabilities=AgentCapabilities(),
+        default_input_modes=["text/plain"],
+        default_output_modes=["application/json"],
+        skills=[AgentSkill(id="stock", name="Inventory", description="Count mugs", tags=["stock"])],
+        supported_interfaces=[
+            AgentInterface(
+                url="http://127.0.0.1:8755/rpc", protocol_binding="JSONRPC", protocol_version="1.0"
+            )
+        ],
+    )
+    worker = Agent(
+        name="Stock desk",
+        model="gpt-6.2-sol",
+        instructions="Report the available stock. Our warehouse has seven blue mugs.",
+        output_type=Stock,
+    )
+    handler = DefaultRequestHandler(
+        agent_executor=executor(worker, run_config=RunConfig(tracing_disabled=True)),
+        task_store=InMemoryTaskStore(),
+        agent_card=card,
+    )
+
+    @asynccontextmanager
+    async def lifespan(app: Starlette) -> AsyncIterator[None]:
+        try:
+            yield
+        finally:
+            await handler.aclose()
+
+    return Starlette(
+        routes=[*create_agent_card_routes(card), *create_jsonrpc_routes(handler, "/rpc")],
+        lifespan=lifespan,
+    )
+
+
+if __name__ == "__main__":
+    uvicorn.run(create_app(), host="127.0.0.1", port=8755)
```

</details>
