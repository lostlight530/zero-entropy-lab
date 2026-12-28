# openai/openai-agents-python · examples/a2a/tool_resources.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/tool_resources.py](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/examples/a2a/tool_resources.py) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `41880cd3c375e300f4072e386fc637cf2922cdd3` |
| 摄取时间 | `2026-12-19T00:57:35.142140+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_tool_resources_py` |

## 本次变化

- 新增行数 `53`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Let a synchronous tool own its database connection on the worker thread."""

import asyncio
import sqlite3
from collections.abc import Callable
from contextlib import closing
from functools import partial
from pathlib import Path
from tempfile import TemporaryDirectory

from a2a.server.agent_execution import RequestContext

from agents import Agent, RunConfig, RunContextWrapper
from agents.decorators import tool
from agents.extensions.a2a import A2AExecutor, A2ARunOptions
from agents.testing import ScriptedModel, function_call
from agents.tracing import set_trace_provider
from agents.tracing.provider import DefaultTraceProvider
from examples.a2a.progress import show_updates

Connect = Callable[[], sqlite3.Connection]


@tool
def lookup(ctx: RunContextWrapper[Connect], product: str) -> str:
    # The worker owns the connection even if the caller cancels the run.
    with closing(ctx.context()) as db:
        row = db.execute("SELECT available FROM stock WHERE product = ?", (product,)).fetchone()
        return f"{row[0]} available" if row else "Unknown product"


async def main() -> None:
    model = ScriptedModel([[function_call("lookup", {"product": "blue mugs"}, call_id="stock")]])
    agent = Agent[Connect](
        name="Inventory", model=model, tools=[lookup], tool_use_behavior="stop_on_first_tool"
    )

    with TemporaryDirectory() as directory:
        path = Path(directory) / "inventory.db"
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("CREATE TABLE stock (product TEXT, available INTEGER)")
            db.execute("INSERT INTO stock VALUES ('blue mugs', 7)")

        def prepare(request: RequestContext) -> A2ARunOptions[Connect]:
            return {"context": partial(sqlite3.connect, path)}

        executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True), prepare=prepare)
        await show_updates(executor, "Check blue mugs")


if __name__ == "__main__":
    set_trace_provider(DefaultTraceProvider())
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 41880cd3c375e300f4072e386fc637cf2922cdd3

@@ -0,0 +1,53 @@

+"""Let a synchronous tool own its database connection on the worker thread."""
+
+import asyncio
+import sqlite3
+from collections.abc import Callable
+from contextlib import closing
+from functools import partial
+from pathlib import Path
+from tempfile import TemporaryDirectory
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
+Connect = Callable[[], sqlite3.Connection]
+
+
+@tool
+def lookup(ctx: RunContextWrapper[Connect], product: str) -> str:
+    # The worker owns the connection even if the caller cancels the run.
+    with closing(ctx.context()) as db:
+        row = db.execute("SELECT available FROM stock WHERE product = ?", (product,)).fetchone()
+        return f"{row[0]} available" if row else "Unknown product"
+
+
+async def main() -> None:
+    model = ScriptedModel([[function_call("lookup", {"product": "blue mugs"}, call_id="stock")]])
+    agent = Agent[Connect](
+        name="Inventory", model=model, tools=[lookup], tool_use_behavior="stop_on_first_tool"
+    )
+
+    with TemporaryDirectory() as directory:
+        path = Path(directory) / "inventory.db"
+        with closing(sqlite3.connect(path)) as db, db:
+            db.execute("CREATE TABLE stock (product TEXT, available INTEGER)")
+            db.execute("INSERT INTO stock VALUES ('blue mugs', 7)")
+
+        def prepare(request: RequestContext) -> A2ARunOptions[Connect]:
+            return {"context": partial(sqlite3.connect, path)}
+
+        executor = A2AExecutor(agent, run_config=RunConfig(tracing_disabled=True), prepare=prepare)
+        await show_updates(executor, "Check blue mugs")
+
+
+if __name__ == "__main__":
+    set_trace_provider(DefaultTraceProvider())
+    asyncio.run(main())
```

</details>
