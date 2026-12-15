# openai/openai-agents-python · examples/a2a/client/as_tool.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/as_tool.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/as_tool.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `d14fa5fa68ab1d492e6b77cc398c5c0f0224ccaa` |
| 摄取时间 | `2026-12-15T15:50:25.089948+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_as_tool_py` |

## 本次变化

- 新增行数 `36`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

import asyncio
from typing import Literal

from a2a.types import Message

from agents import Agent, ModelSettings, RunConfig, Runner
from agents.decorators import tool

from .connection import warehouse


@tool
async def check_stock(color: Literal["blue", "green"]) -> str:
    """Check how many mugs of this color are available."""
    reply = await warehouse().send_message(f"{color} mugs")
    if isinstance(reply, Message):
        count = reply.parts[0].text
        if count.isascii() and count.isdecimal() and len(count) <= 6:
            return f"{count} mugs available"
    return "Stock unavailable"


async def main() -> None:
    agent = Agent(
        name="Inventory",
        model="gpt-6.2-sol",
        model_settings=ModelSettings(tool_choice="required"),
        tools=[check_stock],
        tool_use_behavior="stop_on_first_tool",
    )
    result = await Runner.run(agent, "Count blue mugs", run_config=RunConfig(tracing_disabled=True))
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ d14fa5fa68ab1d492e6b77cc398c5c0f0224ccaa

@@ -0,0 +1,36 @@

+import asyncio
+from typing import Literal
+
+from a2a.types import Message
+
+from agents import Agent, ModelSettings, RunConfig, Runner
+from agents.decorators import tool
+
+from .connection import warehouse
+
+
+@tool
+async def check_stock(color: Literal["blue", "green"]) -> str:
+    """Check how many mugs of this color are available."""
+    reply = await warehouse().send_message(f"{color} mugs")
+    if isinstance(reply, Message):
+        count = reply.parts[0].text
+        if count.isascii() and count.isdecimal() and len(count) <= 6:
+            return f"{count} mugs available"
+    return "Stock unavailable"
+
+
+async def main() -> None:
+    agent = Agent(
+        name="Inventory",
+        model="gpt-6.2-sol",
+        model_settings=ModelSettings(tool_choice="required"),
+        tools=[check_stock],
+        tool_use_behavior="stop_on_first_tool",
+    )
+    result = await Runner.run(agent, "Count blue mugs", run_config=RunConfig(tracing_disabled=True))
+    print(result.final_output)
+
+
+if __name__ == "__main__":
+    asyncio.run(main())
```

</details>
