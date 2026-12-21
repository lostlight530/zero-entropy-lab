# modelcontextprotocol/python-sdk · README.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) |
| 来源文件 | [README.md](https://github.com/modelcontextprotocol/python-sdk/blob/159edd355ced5c9be0ae6f3b8a51981e71af9a8e/README.md) |
| 来源版本 | `159edd355ced5c9be0ae6f3b8a51981e71af9a8e` |
| 来源目录 Tree | `77752fa292d2898f2772e55c5d87f8fbee99debc` |
| 来源内容 Blob | `dfabb81b6f864fd9567582e5ce4a21bd6ca4c124` |
| 摄取时间 | `2026-12-21T00:49:46.409494+00:00` |
| 归属层 | `protocols` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_modelcontextprotocol_python_sdk_readme_md` |

## 本次变化

- 新增行数 `20`.
- 删除行数 `6`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- MCP Python SDK
- What is MCP?
- Features
- Requirements
- Installation
- A server in 15 lines
- A client in 10 lines
- Upgrading from v1
- Contributing
- License

<details>
<summary>展开完整外部原文</summary>

# MCP Python SDK

<div align="center">

<strong>The official Python SDK for building MCP servers and clients</strong>

[![PyPI][pypi-badge]][pypi-url]
[![MIT licensed][mit-badge]][mit-url]
[![Python Version][python-badge]][python-url]
[![Documentation][docs-badge]][docs-url]
[![Protocol][protocol-badge]][protocol-url]
[![Specification][spec-badge]][spec-url]

</div>

**[Documentation](https://py.sdk.modelcontextprotocol.io/)** · [Get started](https://py.sdk.modelcontextprotocol.io/get-started/) · [API reference](https://py.sdk.modelcontextprotocol.io/api/mcp/) · [Migration guide](https://py.sdk.modelcontextprotocol.io/migration/)

## What is MCP?

The [Model Context Protocol](https://modelcontextprotocol.io) lets you build servers that expose data and functionality to LLM applications in a secure, standardized way. Think of it like a web API, but designed for LLM interactions. With this SDK you can:

- **Build MCP servers** that expose tools, resources, and prompts to any MCP host
- **Build MCP clients** that connect to any MCP server
- Speak every standard transport: stdio, Streamable HTTP, and SSE

## Features

- **Schemas from type hints.** Write [tools](https://py.sdk.modelcontextprotocol.io/servers/tools/), [resources](https://py.sdk.modelcontextprotocol.io/servers/resources/) and [prompts](https://py.sdk.modelcontextprotocol.io/servers/prompts/) as Python functions. The SDK generates the schemas and validates the arguments.
- **Works with any MCP host.** [Connect your server](https://py.sdk.modelcontextprotocol.io/get-started/real-host/) to Claude, Cursor, VS Code and others. Your server supports the current protocol version and [earlier versions](https://py.sdk.modelcontextprotocol.io/run/legacy-clients/).
- **Local or remote.** [Run your server](https://py.sdk.modelcontextprotocol.io/run/) over stdio or Streamable HTTP, or [add it to a FastAPI or Starlette app](https://py.sdk.modelcontextprotocol.io/run/asgi/).
- **A client with OAuth.** [Connect to any MCP server](https://py.sdk.modelcontextprotocol.io/client/). The [OAuth client](https://py.sdk.modelcontextprotocol.io/client/oauth/) gets, stores and refreshes access tokens for you.
- **Ready for production.** Require [authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/), trace requests with [OpenTelemetry](https://py.sdk.modelcontextprotocol.io/run/opentelemetry/) and [run multiple workers](https://py.sdk.modelcontextprotocol.io/run/deploy/).
- **Extensions.** Add interactive UIs with [MCP Apps](https://py.sdk.modelcontextprotocol.io/advanced/apps/), serve [Skills](https://py.sdk.modelcontextprotocol.io/advanced/skills/) or [write your own extension](https://py.sdk.modelcontextprotocol.io/advanced/writing-extensions/).
- **Easy to test.** [Call your server from pytest](https://py.sdk.modelcontextprotocol.io/get-started/testing/) in memory, with no subprocess or port.

The SDK averages more than 10 million downloads a day. Projects that use it include the [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python), [FastMCP](https://github.com/PrefectHQ/fastmcp), [Google ADK](https://github.com/google/adk-python), the [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) and [Strands Agents](https://github.com/strands-agents/harness-sdk).

If you find the SDK useful, please [star it on GitHub](https://github.com/modelcontextprotocol/python-sdk).

## Requirements

Python 3.11+.

## Installation

```bash
uv add "mcp[cli]"      # or: pip install "mcp[cli]"
```

The `cli` extra adds the `mcp` command-line tool (`mcp dev`, `mcp run`, `mcp install`) on top of the SDK; install plain `mcp` if you don't need it. For one-off commands, `uv run --with "mcp[cli]" mcp ...` works without a project.

## A server in 15 lines

Create a `server.py`:

<!-- snippet-source docs_src/index/tutorial001.py -->
```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@mcp.resource("greeting://{name}")
def greeting(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}!"
```

_Full example: [docs_src/index/tutorial001.py](https://github.com/modelcontextprotocol/python-sdk/blob/main/docs_src/index/tutorial001.py)_
<!-- /snippet-source -->

That's a complete MCP server: one tool, one templated resource. Open it in the [MCP Inspector](https://github.com/modelcontextprotocol/inspector):

```bash
uv run mcp dev server.py
```

Call `add` with `a=1`, `b=2` and you get `3` back.

Notice what you did **not** write: no JSON Schema (`a: int, b: int` _is_ the schema), no request parsing, no validation code, no protocol handling. Two type-hinted Python functions and a docstring.

[Get started](https://py.sdk.modelcontextprotocol.io/get-started/) takes it from here.

## A client in 10 lines

The same package is a full MCP **client**. Serve `server.py` over HTTP:

```bash
uv run mcp run server.py --transport streamable-http
```

then point a `Client` at it:

```python
import asyncio

from mcp import Client


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        result = await client.call_tool("add", {"a": 1, "b": 2})
        print(result.structured_content)  # {'result': 3}


asyncio.run(main())
```

A URL means Streamable HTTP, the transport you deploy. `Client` can also launch a local server as a stdio subprocess or take any custom transport; [Clients](https://py.sdk.modelcontextprotocol.io/client/) has the rest.

## Upgrading from v1

v2 supports the 2026-07-28 protocol version and [handles tool calls over HTTP faster](https://py.sdk.modelcontextprotocol.io/whats-new/#faster-tool-calls-over-http) than v1. Read [What's new in v2](https://py.sdk.modelcontextprotocol.io/whats-new/), then follow the [migration guide](https://py.sdk.modelcontextprotocol.io/migration/).

## Contributing

We are passionate about supporting contributors of all levels of experience and would love to see you get involved in the project. See the [contributing guide](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md) to get started.

## License

This project is licensed under the MIT License. See the [LICENSE](https://github.com/modelcontextprotocol/python-sdk/blob/main/LICENSE) file for details.

[pypi-badge]: https://img.shields.io/pypi/v/mcp.svg
[pypi-url]: https://pypi.org/project/mcp/
[mit-badge]: https://img.shields.io/pypi/l/mcp.svg
[mit-url]: https://github.com/modelcontextprotocol/python-sdk/blob/main/LICENSE
[python-badge]: https://img.shields.io/pypi/pyversions/mcp.svg
[python-url]: https://www.python.org/downloads/
[docs-badge]: https://img.shields.io/badge/docs-python--sdk-blue.svg
[docs-url]: https://py.sdk.modelcontextprotocol.io/
[protocol-badge]: https://img.shields.io/badge/protocol-modelcontextprotocol.io-blue.svg
[protocol-url]: https://modelcontextprotocol.io
[spec-badge]: https://img.shields.io/badge/spec-spec.modelcontextprotocol.io-blue.svg
[spec-url]: https://modelcontextprotocol.io/specification/latest

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ dfabb81b6f864fd9567582e5ce4a21bd6ca4c124

@@ -2,7 +2,7 @@

 
 <div align="center">
 
-<strong>Python implementation of the Model Context Protocol (MCP)</strong>
+<strong>The official Python SDK for building MCP servers and clients</strong>
 
 [![PyPI][pypi-badge]][pypi-url]
 [![MIT licensed][mit-badge]][mit-url]
@@ -13,11 +13,7 @@

 
 </div>
 
-## Documentation
-
-**The documentation lives at <https://py.sdk.modelcontextprotocol.io/>.**
-
-It has a [Get started guide](https://py.sdk.modelcontextprotocol.io/get-started/), [What's new in v2](https://py.sdk.modelcontextprotocol.io/whats-new/), the [API reference](https://py.sdk.modelcontextprotocol.io/api/mcp/), and the [migration guide](https://py.sdk.modelcontextprotocol.io/migration/).
+**[Documentation](https://py.sdk.modelcontextprotocol.io/)** · [Get started](https://py.sdk.modelcontextprotocol.io/get-started/) · [API reference](https://py.sdk.modelcontextprotocol.io/api/mcp/) · [Migration guide](https://py.sdk.modelcontextprotocol.io/migration/)
 
 ## What is MCP?
 
@@ -26,6 +22,20 @@

 - **Build MCP servers** that expose tools, resources, and prompts to any MCP host
 - **Build MCP clients** that connect to any MCP server
 - Speak every standard transport: stdio, Streamable HTTP, and SSE
+
+## Features
+
+- **Schemas from type hints.** Write [tools](https://py.sdk.modelcontextprotocol.io/servers/tools/), [resources](https://py.sdk.modelcontextprotocol.io/servers/resources/) and [prompts](https://py.sdk.modelcontextprotocol.io/servers/prompts/) as Python functions. The SDK generates the schemas and validates the arguments.
+- **Works with any MCP host.** [Connect your server](https://py.sdk.modelcontextprotocol.io/get-started/real-host/) to Claude, Cursor, VS Code and others. Your server supports the current protocol version and [earlier versions](https://py.sdk.modelcontextprotocol.io/run/legacy-clients/).
+- **Local or remote.** [Run your server](https://py.sdk.modelcontextprotocol.io/run/) over stdio or Streamable HTTP, or [add it to a FastAPI or Starlette app](https://py.sdk.modelcontextprotocol.io/run/asgi/).
+- **A client with OAuth.** [Connect to any MCP server](https://py.sdk.modelcontextprotocol.io/client/). The [OAuth client](https://py.sdk.modelcontextprotocol.io/client/oauth/) gets, stores and refreshes access tokens for you.
+- **Ready for production.** Require [authorization](https://py.sdk.modelcontextprotocol.io/run/authorization/), trace requests with [OpenTelemetry](https://py.sdk.modelcontextprotocol.io/run/opentelemetry/) and [run multiple workers](https://py.sdk.modelcontextprotocol.io/run/deploy/).
+- **Extensions.** Add interactive UIs with [MCP Apps](https://py.sdk.modelcontextprotocol.io/advanced/apps/), serve [Skills](https://py.sdk.modelcontextprotocol.io/advanced/skills/) or [write your own extension](https://py.sdk.modelcontextprotocol.io/advanced/writing-extensions/).
+- **Easy to test.** [Call your server from pytest](https://py.sdk.modelcontextprotocol.io/get-started/testing/) in memory, with no subprocess or port.
+
+The SDK averages more than 10 million downloads a day. Projects that use it include the [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python), [FastMCP](https://github.com/PrefectHQ/fastmcp), [Google ADK](https://github.com/google/adk-python), the [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) and [Strands Agents](https://github.com/strands-agents/harness-sdk).
+
+If you find the SDK useful, please [star it on GitHub](https://github.com/modelcontextprotocol/python-sdk).
 
 ## Requirements
 
@@ -104,6 +114,10 @@

 
 A URL means Streamable HTTP, the transport you deploy. `Client` can also launch a local server as a stdio subprocess or take any custom transport; [Clients](https://py.sdk.modelcontextprotocol.io/client/) has the rest.
 
+## Upgrading from v1
+
+v2 supports the 2026-07-28 protocol version and [handles tool calls over HTTP faster](https://py.sdk.modelcontextprotocol.io/whats-new/#faster-tool-calls-over-http) than v1. Read [What's new in v2](https://py.sdk.modelcontextprotocol.io/whats-new/), then follow the [migration guide](https://py.sdk.modelcontextprotocol.io/migration/).
+
 ## Contributing
 
 We are passionate about supporting contributors of all levels of experience and would love to see you get involved in the project. See the [contributing guide](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md) to get started.
```

</details>
