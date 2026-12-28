# openai/openai-agents-python · examples/a2a/publish_from_tool.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/publish_from_tool.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/publish_from_tool.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `f27519bb7380624e6ee6edd37d8378e9bbac3afc` |
| 摄取时间 | `2026-12-19T00:57:34.107996+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_publish_from_tool_py` |

## 本次变化

- 新增行数 `48`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Publish complete reports while a tool runs, without exposing its return value."""

import asyncio
from dataclasses import dataclass

from a2a.helpers import new_text_artifact

from agents import Agent, RunConfig, RunContextWrapper
from agents.decorators import tool
from agents.extensions.a2a import A2AExecutor, A2APublisher, with_publisher
from agents.testing import ScriptedModel, function_call
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.progress import show_updates


@dataclass
class Job:
    publish: A2APublisher


@tool
async def export_stock(ctx: RunContextWrapper[Job]) -> str:
    for color, count in [("blue", 7), ("green", 2)]:
        await ctx.context.publish(f"Checking {color} mugs")
        await ctx.context.publish(new_text_artifact(color, f"{count} available"))
    return "Internal export finished"


async def main() -> None:
    model = ScriptedModel([[function_call("export_stock", {}, call_id="export")]])
    agent = Agent[Job](
        name="Inventory", model=model, tools=[export_stock], tool_use_behavior="stop_on_first_tool"
    )

    # Both reports are already public. There is no additional final artifact.
    executor = A2AExecutor(
        agent,
        run_config=RunConfig(tracing_disabled=True),
        prepare=lambda request: {"context": with_publisher(Job)},
        output_mapper=lambda result, request: [],
    )
    await show_updates(executor, "Export stock")


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ f27519bb7380624e6ee6edd37d8378e9bbac3afc

@@ -0,0 +1,48 @@

+"""Publish complete reports while a tool runs, without exposing its return value."""
+
+import asyncio
+from dataclasses import dataclass
+
+from a2a.helpers import new_text_artifact
+
+from agents import Agent, RunConfig, RunContextWrapper
+from agents.decorators import tool
+from agents.extensions.a2a import A2AExecutor, A2APublisher, with_publisher
+from agents.testing import ScriptedModel, function_call
+from agents.tracing import set_trace_provider
+from agents.tracing.provider import DefaultTraceProvider
+from examples.a2a.progress import show_updates
+
+
+@dataclass
+class Job:
+    publish: A2APublisher
+
+
+@tool
+async def export_stock(ctx: RunContextWrapper[Job]) -> str:
+    for color, count in [("blue", 7), ("green", 2)]:
+        await ctx.context.publish(f"Checking {color} mugs")
+        await ctx.context.publish(new_text_artifact(color, f"{count} available"))
+    return "Internal export finished"
+
+
+async def main() -> None:
+    model = ScriptedModel([[function_call("export_stock", {}, call_id="export")]])
+    agent = Agent[Job](
+        name="Inventory", model=model, tools=[export_stock], tool_use_behavior="stop_on_first_tool"
+    )
+
+    # Both reports are already public. There is no additional final artifact.
+    executor = A2AExecutor(
+        agent,
+        run_config=RunConfig(tracing_disabled=True),
+        prepare=lambda request: {"context": with_publisher(Job)},
+        output_mapper=lambda result, request: [],
+    )
+    await show_updates(executor, "Export stock")
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
