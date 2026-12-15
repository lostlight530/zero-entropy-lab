# openai/openai-agents-python · examples/a2a/client/stock_report.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/stock_report.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/stock_report.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `fda8d7d163ee5f5b1db85fd3069a62c50fdcaea7` |
| 摄取时间 | `2026-12-15T15:50:29.345391+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_stock_report_py` |

## 本次变化

- 新增行数 `32`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

import asyncio

from pydantic import BaseModel

from agents import Agent, ModelSettings, RunConfig, Runner

from .as_tool import check_stock


class StockReport(BaseModel):
    color: str
    available: int
    shortage: int


async def main() -> None:
    agent = Agent(
        name="Stock planner",
        model="gpt-6.2-sol",
        instructions="Check stock first. Then report the color, available units and missing units.",
        tools=[check_stock],
        model_settings=ModelSettings(tool_choice="required", parallel_tool_calls=False),
        output_type=StockReport,
    )
    result = await Runner.run(
        agent, "We need 8 green mugs.", run_config=RunConfig(tracing_disabled=True), max_turns=3
    )
    print(result.final_output.model_dump_json())


if __name__ == "__main__":
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ fda8d7d163ee5f5b1db85fd3069a62c50fdcaea7

@@ -0,0 +1,32 @@

+import asyncio
+
+from pydantic import BaseModel
+
+from agents import Agent, ModelSettings, RunConfig, Runner
+
+from .as_tool import check_stock
+
+
+class StockReport(BaseModel):
+    color: str
+    available: int
+    shortage: int
+
+
+async def main() -> None:
+    agent = Agent(
+        name="Stock planner",
+        model="gpt-6.2-sol",
+        instructions="Check stock first. Then report the color, available units and missing units.",
+        tools=[check_stock],
+        model_settings=ModelSettings(tool_choice="required", parallel_tool_calls=False),
+        output_type=StockReport,
+    )
+    result = await Runner.run(
+        agent, "We need 8 green mugs.", run_config=RunConfig(tracing_disabled=True), max_turns=3
+    )
+    print(result.final_output.model_dump_json())
+
+
+if __name__ == "__main__":
+    asyncio.run(main())
```

</details>
