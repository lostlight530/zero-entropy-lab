# openai/openai-agents-python · examples/a2a/demo.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/demo.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/demo.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `7868d8d800e335b812e7d86fc9cdfac5af6bdc99` |
| 摄取时间 | `2026-12-19T00:57:33.078627+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_demo_py` |

## 本次变化

- 新增行数 `104`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Shared single-user service and local approvals for the offline examples."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any

from a2a.helpers.proto_helpers import new_text_message
from a2a.server.agent_execution import RequestContext
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentInterface,
    AgentSkill,
    Role,
    SendMessageRequest,
)

from agents import Agent, RunState
from agents.decorators import tool
from agents.extensions.a2a import A2AExecutor

RPC_URL = "https://inventory.example/rpc"
CARD = AgentCard(
    name="Inventory",
    description="Check stock and request a reservation.",
    version="1.0",
    capabilities=AgentCapabilities(streaming=True),
    default_input_modes=["text/plain", "application/json"],
    default_output_modes=["text/plain", "application/json"],
    supported_interfaces=[
        AgentInterface(url=RPC_URL, protocol_binding="JSONRPC", protocol_version="1.0")
    ],
    skills=[
        AgentSkill(id="stock", name="Stock", description="Check or reserve stock.", tags=["shop"])
    ],
)


@tool(needs_approval=True)
async def reserve(quantity: int) -> str:
    """Simulate a reservation after local approval."""
    return f"Reserved {quantity} blue mugs."


class LocalApprovals:
    """Single-user demo. Only local application code can record a decision."""

    def __init__(self, agent: Agent[Any]):
        self.agent = agent
        self.pending: dict[str, str] = {}
        self.decisions: dict[str, bool] = {}

    async def save(self, request: RequestContext, state: RunState[Any, Any]) -> None:
        assert request.task_id
        self.decisions.pop(request.task_id, None)
        # This example stores no application context, including live publishers.
        self.pending[request.task_id] = state.to_string(context_serializer=lambda context: {})

    def decide(self, task_id: str, *, approve: bool) -> None:
        if task_id not in self.pending:
            raise ValueError("Unknown approval")
        self.decisions[task_id] = approve

    async def claim(self, request: RequestContext) -> RunState[Any, Any] | None:
        task_id = request.task_id
        if not task_id or task_id not in self.pending:
            raise ValueError("No pending checkpoint")
        if task_id not in self.decisions:
            return None
        approved = self.decisions[task_id]
        snapshot = self.pending[task_id]
        state = await RunState.from_string(self.agent, snapshot, context_override={})
        (item,) = state.get_interruptions()
        if approved:
            state.approve(item)
        else:
            state.reject(item)
        # This demo serializes requests for each task in one event loop.
        # A shared store needs an atomic claim against the current approval generation.
        if self.pending.get(task_id) != snapshot or self.decisions.get(task_id) != approved:
            raise ValueError("Approval changed during restore")
        del self.pending[task_id]
        del self.decisions[task_id]
        return state


@asynccontextmanager
async def local_handler(
    executor: A2AExecutor, store: InMemoryTaskStore
) -> AsyncIterator[DefaultRequestHandler]:
    """Use the official request handler in memory for a single trusted user."""
    handler = DefaultRequestHandler(agent_executor=executor, task_store=store, agent_card=CARD)
    try:
        yield handler
    finally:
        await handler.aclose()


def request(text: str, *, task_id: str | None = None) -> SendMessageRequest:
    return SendMessageRequest(message=new_text_message(text, role=Role.ROLE_USER, task_id=task_id))

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 7868d8d800e335b812e7d86fc9cdfac5af6bdc99

@@ -0,0 +1,104 @@

+"""Shared single-user service and local approvals for the offline examples."""
+
+from __future__ import annotations
+
+from collections.abc import AsyncIterator
+from contextlib import asynccontextmanager
+from typing import Any
+
+from a2a.helpers.proto_helpers import new_text_message
+from a2a.server.agent_execution import RequestContext
+from a2a.server.request_handlers import DefaultRequestHandler
+from a2a.server.tasks import InMemoryTaskStore
+from a2a.types import (
+    AgentCapabilities,
+    AgentCard,
+    AgentInterface,
+    AgentSkill,
+    Role,
+    SendMessageRequest,
+)
+
+from agents import Agent, RunState
+from agents.decorators import tool
+from agents.extensions.a2a import A2AExecutor
+
+RPC_URL = "https://inventory.example/rpc"
+CARD = AgentCard(
+    name="Inventory",
+    description="Check stock and request a reservation.",
+    version="1.0",
+    capabilities=AgentCapabilities(streaming=True),
+    default_input_modes=["text/plain", "application/json"],
+    default_output_modes=["text/plain", "application/json"],
+    supported_interfaces=[
+        AgentInterface(url=RPC_URL, protocol_binding="JSONRPC", protocol_version="1.0")
+    ],
+    skills=[
+        AgentSkill(id="stock", name="Stock", description="Check or reserve stock.", tags=["shop"])
+    ],
+)
+
+
+@tool(needs_approval=True)
+async def reserve(quantity: int) -> str:
+    """Simulate a reservation after local approval."""
+    return f"Reserved {quantity} blue mugs."
+
+
+class LocalApprovals:
+    """Single-user demo. Only local application code can record a decision."""
+
+    def __init__(self, agent: Agent[Any]):
+        self.agent = agent
+        self.pending: dict[str, str] = {}
+        self.decisions: dict[str, bool] = {}
+
+    async def save(self, request: RequestContext, state: RunState[Any, Any]) -> None:
+        assert request.task_id
+        self.decisions.pop(request.task_id, None)
+        # This example stores no application context, including live publishers.
+        self.pending[request.task_id] = state.to_string(context_serializer=lambda context: {})
+
+    def decide(self, task_id: str, *, approve: bool) -> None:
+        if task_id not in self.pending:
+            raise ValueError("Unknown approval")
+        self.decisions[task_id] = approve
+
+    async def claim(self, request: RequestContext) -> RunState[Any, Any] | None:
+        task_id = request.task_id
+        if not task_id or task_id not in self.pending:
+            raise ValueError("No pending checkpoint")
+        if task_id not in self.decisions:
+            return None
+        approved = self.decisions[task_id]
+        snapshot = self.pending[task_id]
+        state = await RunState.from_string(self.agent, snapshot, context_override={})
+        (item,) = state.get_interruptions()
+        if approved:
+            state.approve(item)
+        else:
+            state.reject(item)
+        # This demo serializes requests for each task in one event loop.
+        # A shared store needs an atomic claim against the current approval generation.
+        if self.pending.get(task_id) != snapshot or self.decisions.get(task_id) != approved:
+            raise ValueError("Approval changed during restore")
+        del self.pending[task_id]
+        del self.decisions[task_id]
+        return state
+
+
+@asynccontextmanager
+async def local_handler(
+    executor: A2AExecutor, store: InMemoryTaskStore
+) -> AsyncIterator[DefaultRequestHandler]:
+    """Use the official request handler in memory for a single trusted user."""
+    handler = DefaultRequestHandler(agent_executor=executor, task_store=store, agent_card=CARD)
+    try:
+        yield handler
+    finally:
+        await handler.aclose()
+
+
+def request(text: str, *, task_id: str | None = None) -> SendMessageRequest:
+    return SendMessageRequest(message=new_text_message(text, role=Role.ROLE_USER, task_id=task_id))
```

</details>
