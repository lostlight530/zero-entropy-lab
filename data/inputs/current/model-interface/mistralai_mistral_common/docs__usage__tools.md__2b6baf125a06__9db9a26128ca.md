# mistralai/mistral-common · docs/usage/tools.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [mistralai/mistral-common](https://github.com/mistralai/mistral-common) |
| 来源文件 | [docs/usage/tools.md](https://github.com/mistralai/mistral-common/blob/9db9a26128ca9956cede7d59a5d5d37ae4fea330/docs/usage/tools.md) |
| 来源版本 | `9db9a26128ca9956cede7d59a5d5d37ae4fea330` |
| 来源目录 Tree | `035f9fc5d65c3445a82b3a2e88396e8507b41778` |
| 来源内容 Blob | `2b6baf125a06e8c2ba43df51b24a2c0f027fa195` |
| 摄取时间 | `2026-12-28T08:55:59.386741+00:00` |
| 归属层 | `model-interface` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/mistralai_mistral_common/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@4adcee9c2e8b32a8bba89210ecf9bede1bf993ba` |
| 记忆实体 | `external_doc_mistralai_mistral_common_docs_usage_tools_md` |

## 本次变化

- 新增行数 `155`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Tools
- Define tools
- Tool calling and messages
- Putting it all together

<details>
<summary>展开完整外部原文</summary>

# Tools

To execute external tools, like searching the web, LLMs need to be given the ability to call such tools whenever they see fit. This is usually achieved by adding all available tools that the LLM can call into the context of the [ChatCompletionRequest][mistral_common.protocol.instruct.request.ChatCompletionRequest] and representing tool calls as well as tool messages as their own objects.

## Define tools

To define tools in `mistral-common`, you use the [Tool][mistral_common.protocol.instruct.tool_calls.Tool] class. Let's define a simple tool that fetches the current weather for a given city.

The example function below is not a real call that calls the weather, but it very well be an call to a weather API. We hardcode random numbers here just for demonstrative purposes.

```python
from mistral_common.protocol.instruct.tool_calls import Tool, Function


def get_current_weather(location: str, format: str) -> int:
    """Get the current weather in a given location"""
    if "tokyo" in location.lower():
        return 22 if format == "celsius" else 72
    elif "san francisco" in location.lower():
        return 14 if format == "celsius" else 57
    elif "paris" in location.lower():
        return 18 if format == "celsius" else 64
    else:
        return 20 if format == "celsius" else 68

weather_tool = Tool(
    function=Function(
        name="get_current_weather",
        description="Get the current weather",
        parameters={
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city and state, e.g. San Francisco, CA",
                },
                "format": {
                    "type": "string",
                    "enum": ["celsius", "fahrenheit"],
                    "description": "The temperature unit to use. Infer this from the user's location.",
                },
            },
            "required": ["location", "format"],
        },
    )
)
```

## Tool calling and messages

When a model decides to call a tool, it will add a [ToolCall][mistral_common.protocol.instruct.tool_calls.ToolCall] to the [AssistantMessage][mistral_common.protocol.instruct.messages.AssistantMessage]. The tool call will have an `id` and a [FunctionCall][mistral_common.protocol.instruct.tool_calls.FunctionCall] with the name of the function and the arguments to pass to it.

```python
from mistral_common.protocol.instruct.messages import AssistantMessage
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    FunctionCall,
    Tool,
    ToolCall,
)


AssistantMessage(
    content=None,
    tool_calls=[
        ToolCall(
            id="VvvODy9mT",
            function=FunctionCall(
                name="get_current_weather",
                arguments='{"location": "Paris, France", "format": "celsius"}',
            ),
        )
    ],
)
```

Then you can execute the function and return the result in a [ToolMessage][mistral_common.protocol.instruct.messages.ToolMessage]. The [ToolMessage][mistral_common.protocol.instruct.messages.ToolMessage] must have the same `id` as the [ToolCall][mistral_common.protocol.instruct.tool_calls.ToolCall] it's responding to.

```python
from mistral_common.protocol.instruct.messages import ToolMessage


ToolMessage(tool_call_id="VvvODy9mT", name="get_current_weather", content="22")
```

## Putting it all together

Now we can put it all together and create a [ChatCompletionRequest][mistral_common.protocol.instruct.request.ChatCompletionRequest] with the tools and the messages. We can then use the [MistralTokenizer][mistral_common.tokens.tokenizers.mistral.MistralTokenizer] to encode the request.

```python
from mistral_common.protocol.instruct.messages import (
    AssistantMessage,
    SystemMessage,
    ToolMessage,
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    FunctionCall,
    Tool,
    ToolCall,
)
from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

request = ChatCompletionRequest(
    messages=[
        SystemMessage(content="You are a helpful assistant."),
        UserMessage(content="What's the weather like in Paris?"),
        AssistantMessage(
            content=None,
            tool_calls=[
                ToolCall(
                    id="VvvODy9mT",
                    function=FunctionCall(
                        name="get_current_weather",
                        arguments='{"location": "Paris, France", "format": "celsius"}',
                    ),
                )
            ],
        ),
        ToolMessage(tool_call_id="VvvODy9mT", name="get_current_weather", content="22"),
    ],
    tools=[
        Tool(
            function=Function(
                name="get_current_weather",
                description="Get the current weather",
                parameters={
                    "type": "object",
                    "properties": {
                        "location": {
                            "type": "string",
                            "description": "The city and state, e.g. San Francisco, CA",
                        },
                        "format": {
                            "type": "string",
                            "enum": ["celsius", "fahrenheit"],
                            "description": "The temperature unit to use. Infer this from the user's location.",
                        },
                    },
                    "required": ["location", "format"],
                },
            )
        )
    ],
)

tokenizer = MistralTokenizer.v3()
tokens = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED).tokens
```

Now the model can use the tool result to answer the user's question.

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 2b6baf125a06e8c2ba43df51b24a2c0f027fa195

@@ -0,0 +1,155 @@

+# Tools
+
+To execute external tools, like searching the web, LLMs need to be given the ability to call such tools whenever they see fit. This is usually achieved by adding all available tools that the LLM can call into the context of the [ChatCompletionRequest][mistral_common.protocol.instruct.request.ChatCompletionRequest] and representing tool calls as well as tool messages as their own objects.
+
+## Define tools
+
+To define tools in `mistral-common`, you use the [Tool][mistral_common.protocol.instruct.tool_calls.Tool] class. Let's define a simple tool that fetches the current weather for a given city.
+
+The example function below is not a real call that calls the weather, but it very well be an call to a weather API. We hardcode random numbers here just for demonstrative purposes.
+
+```python
+from mistral_common.protocol.instruct.tool_calls import Tool, Function
+
+
+def get_current_weather(location: str, format: str) -> int:
+    """Get the current weather in a given location"""
+    if "tokyo" in location.lower():
+        return 22 if format == "celsius" else 72
+    elif "san francisco" in location.lower():
+        return 14 if format == "celsius" else 57
+    elif "paris" in location.lower():
+        return 18 if format == "celsius" else 64
+    else:
+        return 20 if format == "celsius" else 68
+
+weather_tool = Tool(
+    function=Function(
+        name="get_current_weather",
+        description="Get the current weather",
+        parameters={
+            "type": "object",
+            "properties": {
+                "location": {
+                    "type": "string",
+                    "description": "The city and state, e.g. San Francisco, CA",
+                },
+                "format": {
+                    "type": "string",
+                    "enum": ["celsius", "fahrenheit"],
+                    "description": "The temperature unit to use. Infer this from the user's location.",
+                },
+            },
+            "required": ["location", "format"],
+        },
+    )
+)
+```
+
+## Tool calling and messages
+
+When a model decides to call a tool, it will add a [ToolCall][mistral_common.protocol.instruct.tool_calls.ToolCall] to the [AssistantMessage][mistral_common.protocol.instruct.messages.AssistantMessage]. The tool call will have an `id` and a [FunctionCall][mistral_common.protocol.instruct.tool_calls.FunctionCall] with the name of the function and the arguments to pass to it.
+
+```python
+from mistral_common.protocol.instruct.messages import AssistantMessage
+from mistral_common.protocol.instruct.request import ChatCompletionRequest
+from mistral_common.protocol.instruct.tool_calls import (
+    Function,
+    FunctionCall,
+    Tool,
+    ToolCall,
+)
+
+
+AssistantMessage(
+    content=None,
+    tool_calls=[
+        ToolCall(
+            id="VvvODy9mT",
+            function=FunctionCall(
+                name="get_current_weather",
+                arguments='{"location": "Paris, France", "format": "celsius"}',
+            ),
+        )
+    ],
+)
+```
+
+Then you can execute the function and return the result in a [ToolMessage][mistral_common.protocol.instruct.messages.ToolMessage]. The [ToolMessage][mistral_common.protocol.instruct.messages.ToolMessage] must have the same `id` as the [ToolCall][mistral_common.protocol.instruct.tool_calls.ToolCall] it's responding to.
+
+```python
+from mistral_common.protocol.instruct.messages import ToolMessage
+
+
+ToolMessage(tool_call_id="VvvODy9mT", name="get_current_weather", content="22")
+```
+
+## Putting it all together
+
+Now we can put it all together and create a [ChatCompletionRequest][mistral_common.protocol.instruct.request.ChatCompletionRequest] with the tools and the messages. We can then use the [MistralTokenizer][mistral_common.tokens.tokenizers.mistral.MistralTokenizer] to encode the request.
+
+```python
+from mistral_common.protocol.instruct.messages import (
+    AssistantMessage,
+    SystemMessage,
+    ToolMessage,
+    UserMessage,
+)
+from mistral_common.protocol.instruct.request import ChatCompletionRequest
+from mistral_common.protocol.instruct.tool_calls import (
+    Function,
+    FunctionCall,
+    Tool,
+    ToolCall,
+)
+from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy
+from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
+
+request = ChatCompletionRequest(
+    messages=[
+        SystemMessage(content="You are a helpful assistant."),
+        UserMessage(content="What's the weather like in Paris?"),
+        AssistantMessage(
+            content=None,
+            tool_calls=[
+                ToolCall(
+                    id="VvvODy9mT",
+                    function=FunctionCall(
+                        name="get_current_weather",
+                        arguments='{"location": "Paris, France", "format": "celsius"}',
+                    ),
+                )
+            ],
+        ),
+        ToolMessage(tool_call_id="VvvODy9mT", name="get_current_weather", content="22"),
+    ],
+    tools=[
+        Tool(
+            function=Function(
+                name="get_current_weather",
+                description="Get the current weather",
+                parameters={
+                    "type": "object",
+                    "properties": {
+                        "location": {
+                            "type": "string",
+                            "description": "The city and state, e.g. San Francisco, CA",
+                        },
+                        "format": {
+                            "type": "string",
+                            "enum": ["celsius", "fahrenheit"],
+                            "description": "The temperature unit to use. Infer this from the user's location.",
+                        },
+                    },
+                    "required": ["location", "format"],
+                },
+            )
+        )
+    ],
+)
+
+tokenizer = MistralTokenizer.v3()
+tokens = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED).tokens
+```
+
+Now the model can use the tool result to answer the user's question.
```

</details>
