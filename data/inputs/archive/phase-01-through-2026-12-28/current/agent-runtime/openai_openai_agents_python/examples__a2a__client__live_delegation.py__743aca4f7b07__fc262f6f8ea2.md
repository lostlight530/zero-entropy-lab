# openai/openai-agents-python · examples/a2a/client/live_delegation.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/a2a/client/live_delegation.py](https://github.com/openai/openai-agents-python/blob/fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3/examples/a2a/client/live_delegation.py) |
| 来源版本 | `fc262f6f8ea2ad39d6f356f6a8149f5eb5da6ad3` |
| 来源目录 Tree | `91a652ac67cddc04152f45e8d3e10d5777b7c614` |
| 来源内容 Blob | `743aca4f7b07418139f96802555db1c0f07ae6a0` |
| 摄取时间 | `2026-12-15T15:50:27.206643+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_examples_a2a_client_live_delegation_py` |

## 本次变化

- 新增行数 `57`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Use a remote model's structured stock count to plan an order."""

import asyncio

from a2a.types import Task, TaskState
from pydantic import BaseModel, Field

from agents import Agent, ModelSettings, RunConfig, Runner
from agents.decorators import tool
from agents.extensions.a2a import A2AClient


class Stock(BaseModel):
    available: int = Field(ge=0, le=1_000_000)


class OrderPlan(BaseModel):
    available: int
    shortage: int


@tool(failure_error_function=None)
async def check_blue_mugs() -> int:
    """Ask the stock desk how many blue mugs are available."""
    client = A2AClient(
        rpc_url="http://127.0.0.1:8755/rpc",
        card_url="http://127.0.0.1:8755/.well-known/agent-card.json",
    )
    reply = await client.send_message(
        "Count blue mugs.", accepted_output_modes=["application/json"]
    )
    if not isinstance(reply, Task) or reply.status.state != TaskState.TASK_STATE_COMPLETED:
        raise RuntimeError("The stock desk did not complete the lookup")
    (artifact,) = reply.artifacts
    (part,) = artifact.parts
    if not part.HasField("data") or not part.data.HasField("struct_value"):
        raise RuntimeError("Expected a stock report")
    return Stock.model_validate(dict(part.data.struct_value)).available


async def main() -> None:
    buyer = Agent(
        name="Buyer",
        model="gpt-6.2-sol",
        instructions="Look up stock once. Report the available quantity and how many more we need.",
        tools=[check_blue_mugs],
        model_settings=ModelSettings(tool_choice="required", parallel_tool_calls=False),
        output_type=OrderPlan,
    )
    run = await Runner.run(
        buyer, "We need ten blue mugs.", run_config=RunConfig(tracing_disabled=True), max_turns=3
    )
    print(run.final_output.model_dump_json())


if __name__ == "__main__":
    asyncio.run(main())

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 743aca4f7b07418139f96802555db1c0f07ae6a0

@@ -0,0 +1,57 @@

+"""Use a remote model's structured stock count to plan an order."""
+
+import asyncio
+
+from a2a.types import Task, TaskState
+from pydantic import BaseModel, Field
+
+from agents import Agent, ModelSettings, RunConfig, Runner
+from agents.decorators import tool
+from agents.extensions.a2a import A2AClient
+
+
+class Stock(BaseModel):
+    available: int = Field(ge=0, le=1_000_000)
+
+
+class OrderPlan(BaseModel):
+    available: int
+    shortage: int
+
+
+@tool(failure_error_function=None)
+async def check_blue_mugs() -> int:
+    """Ask the stock desk how many blue mugs are available."""
+    client = A2AClient(
+        rpc_url="http://127.0.0.1:8755/rpc",
+        card_url="http://127.0.0.1:8755/.well-known/agent-card.json",
+    )
+    reply = await client.send_message(
+        "Count blue mugs.", accepted_output_modes=["application/json"]
+    )
+    if not isinstance(reply, Task) or reply.status.state != TaskState.TASK_STATE_COMPLETED:
+        raise RuntimeError("The stock desk did not complete the lookup")
+    (artifact,) = reply.artifacts
+    (part,) = artifact.parts
+    if not part.HasField("data") or not part.data.HasField("struct_value"):
+        raise RuntimeError("Expected a stock report")
+    return Stock.model_validate(dict(part.data.struct_value)).available
+
+
+async def main() -> None:
+    buyer = Agent(
+        name="Buyer",
+        model="gpt-6.2-sol",
+        instructions="Look up stock once. Report the available quantity and how many more we need.",
+        tools=[check_blue_mugs],
+        model_settings=ModelSettings(tool_choice="required", parallel_tool_calls=False),
+        output_type=OrderPlan,
+    )
+    run = await Runner.run(
+        buyer, "We need ten blue mugs.", run_config=RunConfig(tracing_disabled=True), max_turns=3
+    )
+    print(run.final_output.model_dump_json())
+
+
+if __name__ == "__main__":
+    asyncio.run(main())
```

</details>
