# openai/openai-agents-python · examples/a2a/application_context.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/application_context.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/application_context.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `5e2b15ef2aa9e319092345204ebb4a2267b464e5` |
| 摄取时间 | `2026-12-19T00:57:30.374702+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_application_context_py` |

## 本次变化

- 新增行数 `43`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Provide application data to a tool without adding it to the model input."""

import asyncio
from dataclasses import dataclass

from a2a.server.agent_execution import RequestContext

from agents import Agent, RunConfig, RunContextWrapper
from agents.decorators import tool
from agents.extensions.a2a import A2AExecutor, A2ARunOptions
from agents.testing import ScriptedModel, function_call
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.progress import show_updates


@dataclass
class Warehouse:
    location: str


def prepare(request: RequestContext) -> A2ARunOptions[Warehouse]:
    # A real application could look up the authenticated user's preferred store.
    return {"context": Warehouse(location="Central")}


@tool
async def pickup(ctx: RunContextWrapper[Warehouse]) -> str:
    return f"Pickup at {ctx.context.location}."


async def main() -> None:
    model = ScriptedModel([[function_call("pickup", {}, call_id="store")]])
    agent = Agent[Warehouse](
        name="Inventory", model=model, tools=[pickup], tool_use_behavior="stop_on_first_tool"
    )
    executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True), prepare=prepare)
    await show_updates(executor, "Where can I collect my order?")


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 5e2b15ef2aa9e319092345204ebb4a2267b464e5

@@ -0,0 +1,43 @@

+"""Provide application data to a tool without adding it to the model input."""
+
+import asyncio
+from dataclasses import dataclass
+
+from a2a.server.agent_execution import RequestContext
+
+from agents import Agent, RunConfig, RunContextWrapper
+from agents.decorators import tool
+from agents.extensions.a2a import A2AExecutor, A2ARunOptions
+from agents.testing import ScriptedModel, function_call
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.progress import show_updates
+
+
+@dataclass
+class Warehouse:
+    location: str
+
+
+def prepare(request: RequestContext) -> A2ARunOptions[Warehouse]:
+    # A real application could look up the authenticated user's preferred store.
+    return {"context": Warehouse(location="Central")}
+
+
+@tool
+async def pickup(ctx: RunContextWrapper[Warehouse]) -> str:
+    return f"Pickup at {ctx.context.location}."
+
+
+async def main() -> None:
+    model = ScriptedModel([[function_call("pickup", {}, call_id="store")]])
+    agent = Agent[Warehouse](
+        name="Inventory", model=model, tools=[pickup], tool_use_behavior="stop_on_first_tool"
+    )
+    executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True), prepare=prepare)
+    await show_updates(executor, "Where can I collect my order?")
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
