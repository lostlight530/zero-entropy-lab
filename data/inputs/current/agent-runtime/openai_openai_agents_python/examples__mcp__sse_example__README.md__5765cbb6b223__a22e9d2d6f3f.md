# openai/openai-agents-python · examples/mcp/sse_example/README.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [examples/mcp/sse_example/README.md](https://github.com/openai/openai-agents-python/blob/a22e9d2d6f3fff77031e7ebef3f0a5d9a00eb7d2/examples/mcp/sse_example/README.md) |
| 来源版本 | `a22e9d2d6f3fff77031e7ebef3f0a5d9a00eb7d2` |
| 来源目录 Tree | `89a9e7451df8e1fb156ea6187d2c01598996fba8` |
| 来源内容 Blob | `5765cbb6b223700107d4d20dd0af5fd7916558ff` |
| 摄取时间 | `2026-12-09T06:15:23.427139+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `doc_openai_openai_agents_python_examples_mcp_sse_example_readme_md_9a667d31e1b5` |

## 本次变化

- 新增行数 `2`.
- 删除行数 `2`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- MCP SSE Example
- Details

<details>
<summary>展开完整外部原文</summary>

# MCP SSE Example

This repository example targets MCP Python SDK v2. The command below uses an isolated environment because the repository locks MCP v1 for Blaxel. The Agents SDK client itself supports both MCP v1 and v2.

This example uses a local SSE server in [server.py](server.py).

Run the example via:

```
uv run --isolated --with mcp==2.3.0 python examples/mcp/sse_example/main.py
```

## Details

The example uses the `MCPServerSse` class from `agents.mcp`. The server runs in a sub-process at `https://localhost:8000/sse`.

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 5765cbb6b223700107d4d20dd0af5fd7916558ff

@@ -1,13 +1,13 @@

 # MCP SSE Example
 
-This repository example targets MCP Python SDK v2 and is intended to run with the repository's locked development environment. The Agents SDK client itself supports both MCP v1 and v2.
+This repository example targets MCP Python SDK v2. The command below uses an isolated environment because the repository locks MCP v1 for Blaxel. The Agents SDK client itself supports both MCP v1 and v2.
 
 This example uses a local SSE server in [server.py](server.py).
 
 Run the example via:
 
 ```
-uv run python examples/mcp/sse_example/main.py
+uv run --isolated --with mcp==2.3.0 python examples/mcp/sse_example/main.py
 ```
 
 ## Details
```

</details>
