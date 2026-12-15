# openai/openai-agents-python · examples/a2a/client/server.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/server.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/server.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `e7212cfb038f3da457db8910f1b7501ec07e887e` |
| 摄取时间 | `2026-12-15T15:50:29.058302+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_server_py` |

## 本次变化

- 新增行数 `143`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Single-user demo peer using the official A2A server routes."""

from time import monotonic
from typing import cast
from uuid import uuid4

from a2a.server.request_handlers import RequestHandler
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentInterface,
    AgentSkill,
    CancelTaskRequest,
    GetTaskRequest,
    Message,
    Part,
    Role,
    SendMessageRequest,
    Task,
    TaskState,
    TaskStatus,
)
from google.protobuf.struct_pb2 import Value
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

from .connection import BASE_URL


class Warehouse:
    """Implement just the three operations used by these local examples."""

    def __init__(self) -> None:
        self.tasks: dict[str, Task] = {}
        self.ready_at: dict[str, float] = {}
        self.pending_reservations: set[str] = set()

    async def on_message_send(self, params: SendMessageRequest, context: object) -> Message | Task:
        message = params.message
        item = message.parts[0]
        conversation = message.context_id or uuid4().hex
        if message.task_id:
            task = self.tasks[message.task_id]
            if (
                task.status.state != TaskState.TASK_STATE_INPUT_REQUIRED
                or task.context_id != conversation
            ):
                return task
            if task.id in self.pending_reservations:
                if item.text == "confirm":
                    self.pending_reservations.remove(task.id)
                    task.status.state = TaskState.TASK_STATE_COMPLETED
                    task.artifacts.add(
                        artifact_id="receipt", parts=[Part(text="Reserved one blue mug")]
                    )
            elif (
                item.HasField("data")
                and item.data.struct_value["site"] == "east"
                and "application/json" in params.configuration.accepted_output_modes
            ):
                task.status.state = TaskState.TASK_STATE_COMPLETED
                data = Value()
                data.struct_value.update({"available": 7})
                task.artifacts.add(artifact_id="stock", parts=[Part(data=data)])
            return task
        states = {
            "recount": TaskState.TASK_STATE_WORKING,
            "report": TaskState.TASK_STATE_WORKING,
            "prepare reservation": TaskState.TASK_STATE_INPUT_REQUIRED,
            "select warehouse": TaskState.TASK_STATE_INPUT_REQUIRED,
            "closed site": TaskState.TASK_STATE_FAILED,
        }
        if item.text in states:
            task = Task(
                id=uuid4().hex, context_id=conversation, status=TaskStatus(state=states[item.text])
            )
            self.tasks[task.id] = task
            if item.text == "prepare reservation":
                self.pending_reservations.add(task.id)
            if item.text == "report":
                self.ready_at[task.id] = monotonic() + 0.2
            return task
        count = "7" if item.text == "blue mugs" else "3"
        return Message(
            message_id=uuid4().hex,
            context_id=conversation,
            role=Role.ROLE_AGENT,
            parts=[Part(text=count)],
        )

    async def on_get_task(self, params: GetTaskRequest, context: object) -> Task | None:
        task = self.tasks.get(params.id)
        if task and params.id in self.ready_at and monotonic() >= self.ready_at[params.id]:
            del self.ready_at[params.id]
            if task.status.state == TaskState.TASK_STATE_WORKING:
                task.status.state = TaskState.TASK_STATE_COMPLETED
                task.artifacts.add(artifact_id="report", parts=[Part(text="10 mugs")])
        return task

    async def on_cancel_task(self, params: CancelTaskRequest, context: object) -> Task | None:
        task = self.tasks.get(params.id)
        if task and task.status.state == TaskState.TASK_STATE_WORKING:
            task.status.state = TaskState.TASK_STATE_CANCELED
        return task


async def check_demo_headers(request: Request, call_next: RequestResponseEndpoint) -> Response:
    # These fixed labels only demonstrate separate credential scopes on loopback.
    expected = {"/private/card": "card-reader", "/private/rpc": "stock-reader"}
    path = request.url.path
    if path in expected and request.headers.get("X-Demo-Role") != expected[path]:
        return Response(status_code=403)
    return await call_next(request)


card = AgentCard(
    name="Warehouse",
    description="Check mug inventory",
    version="1",
    capabilities=AgentCapabilities(),
    default_input_modes=["text/plain", "application/json"],
    default_output_modes=["text/plain", "application/json"],
    skills=[AgentSkill(id="stock", name="Inventory", description="Count mugs", tags=["stock"])],
    supported_interfaces=[
        AgentInterface(url=f"{BASE_URL}/rpc", protocol_binding="JSONRPC", protocol_version="1.0")
    ],
)
private_card = AgentCard()
private_card.CopyFrom(card)
private_card.supported_interfaces[0].url = f"{BASE_URL}/private/rpc"
app = Starlette(
    middleware=[Middleware(BaseHTTPMiddleware, dispatch=check_demo_headers)],
    routes=[
        *create_agent_card_routes(private_card, card_url="/private/card"),
        *create_jsonrpc_routes(cast(RequestHandler, Warehouse()), "/private/rpc"),
        *create_agent_card_routes(card),
        *create_jsonrpc_routes(cast(RequestHandler, Warehouse()), "/rpc"),
    ],
)

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ e7212cfb038f3da457db8910f1b7501ec07e887e

@@ -0,0 +1,143 @@

+"""Single-user demo peer using the official A2A server routes."""
+
+from time import monotonic
+from typing import cast
+from uuid import uuid4
+
+from a2a.server.request_handlers import RequestHandler
+from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
+from a2a.types import (
+    AgentCapabilities,
+    AgentCard,
+    AgentInterface,
+    AgentSkill,
+    CancelTaskRequest,
+    GetTaskRequest,
+    Message,
+    Part,
+    Role,
+    SendMessageRequest,
+    Task,
+    TaskState,
+    TaskStatus,
+)
+from google.protobuf.struct_pb2 import Value
+from starlette.applications import Starlette
+from starlette.middleware import Middleware
+from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
+from starlette.requests import Request
+from starlette.responses import Response
+
+from .connection import BASE_URL
+
+
+class Warehouse:
+    """Implement just the three operations used by these local examples."""
+
+    def __init__(self) -> None:
+        self.tasks: dict[str, Task] = {}
+        self.ready_at: dict[str, float] = {}
+        self.pending_reservations: set[str] = set()
+
+    async def on_message_send(self, params: SendMessageRequest, context: object) -> Message | Task:
+        message = params.message
+        item = message.parts[0]
+        conversation = message.context_id or uuid4().hex
+        if message.task_id:
+            task = self.tasks[message.task_id]
+            if (
+                task.status.state != TaskState.TASK_STATE_INPUT_REQUIRED
+                or task.context_id != conversation
+            ):
+                return task
+            if task.id in self.pending_reservations:
+                if item.text == "confirm":
+                    self.pending_reservations.remove(task.id)
+                    task.status.state = TaskState.TASK_STATE_COMPLETED
+                    task.artifacts.add(
+                        artifact_id="receipt", parts=[Part(text="Reserved one blue mug")]
+                    )
+            elif (
+                item.HasField("data")
+                and item.data.struct_value["site"] == "east"
+                and "application/json" in params.configuration.accepted_output_modes
+            ):
+                task.status.state = TaskState.TASK_STATE_COMPLETED
+                data = Value()
+                data.struct_value.update({"available": 7})
+                task.artifacts.add(artifact_id="stock", parts=[Part(data=data)])
+            return task
+        states = {
+            "recount": TaskState.TASK_STATE_WORKING,
+            "report": TaskState.TASK_STATE_WORKING,
+            "prepare reservation": TaskState.TASK_STATE_INPUT_REQUIRED,
+            "select warehouse": TaskState.TASK_STATE_INPUT_REQUIRED,
+            "closed site": TaskState.TASK_STATE_FAILED,
+        }
+        if item.text in states:
+            task = Task(
+                id=uuid4().hex, context_id=conversation, status=TaskStatus(state=states[item.text])
+            )
+            self.tasks[task.id] = task
+            if item.text == "prepare reservation":
+                self.pending_reservations.add(task.id)
+            if item.text == "report":
+                self.ready_at[task.id] = monotonic() + 0.2
+            return task
+        count = "7" if item.text == "blue mugs" else "3"
+        return Message(
+            message_id=uuid4().hex,
+            context_id=conversation,
+            role=Role.ROLE_AGENT,
+            parts=[Part(text=count)],
+        )
+
+    async def on_get_task(self, params: GetTaskRequest, context: object) -> Task | None:
+        task = self.tasks.get(params.id)
+        if task and params.id in self.ready_at and monotonic() >= self.ready_at[params.id]:
+            del self.ready_at[params.id]
+            if task.status.state == TaskState.TASK_STATE_WORKING:
+                task.status.state = TaskState.TASK_STATE_COMPLETED
+                task.artifacts.add(artifact_id="report", parts=[Part(text="10 mugs")])
+        return task
+
+    async def on_cancel_task(self, params: CancelTaskRequest, context: object) -> Task | None:
+        task = self.tasks.get(params.id)
+        if task and task.status.state == TaskState.TASK_STATE_WORKING:
+            task.status.state = TaskState.TASK_STATE_CANCELED
+        return task
+
+
+async def check_demo_headers(request: Request, call_next: RequestResponseEndpoint) -> Response:
+    # These fixed labels only demonstrate separate credential scopes on loopback.
+    expected = {"/private/card": "card-reader", "/private/rpc": "stock-reader"}
+    path = request.url.path
+    if path in expected and request.headers.get("X-Demo-Role") != expected[path]:
+        return Response(status_code=403)
+    return await call_next(request)
+
+
+card = AgentCard(
+    name="Warehouse",
+    description="Check mug inventory",
+    version="1",
+    capabilities=AgentCapabilities(),
+    default_input_modes=["text/plain", "application/json"],
+    default_output_modes=["text/plain", "application/json"],
+    skills=[AgentSkill(id="stock", name="Inventory", description="Count mugs", tags=["stock"])],
+    supported_interfaces=[
+        AgentInterface(url=f"{BASE_URL}/rpc", protocol_binding="JSONRPC", protocol_version="1.0")
+    ],
+)
+private_card = AgentCard()
+private_card.CopyFrom(card)
+private_card.supported_interfaces[0].url = f"{BASE_URL}/private/rpc"
+app = Starlette(
+    middleware=[Middleware(BaseHTTPMiddleware, dispatch=check_demo_headers)],
+    routes=[
+        *create_agent_card_routes(private_card, card_url="/private/card"),
+        *create_jsonrpc_routes(cast(RequestHandler, Warehouse()), "/private/rpc"),
+        *create_agent_card_routes(card),
+        *create_jsonrpc_routes(cast(RequestHandler, Warehouse()), "/rpc"),
+    ],
+)
```

</details>
