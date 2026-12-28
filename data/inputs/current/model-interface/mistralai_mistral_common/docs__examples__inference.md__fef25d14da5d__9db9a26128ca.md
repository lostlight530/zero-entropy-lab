# mistralai/mistral-common · docs/examples/inference.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [mistralai/mistral-common](https://github.com/mistralai/mistral-common) |
| 来源文件 | [docs/examples/inference.md](https://github.com/mistralai/mistral-common/blob/9db9a26128ca9956cede7d59a5d5d37ae4fea330/docs/examples/inference.md) |
| 来源版本 | `9db9a26128ca9956cede7d59a5d5d37ae4fea330` |
| 来源目录 Tree | `035f9fc5d65c3445a82b3a2e88396e8507b41778` |
| 来源内容 Blob | `fef25d14da5d3a71acfec42ac9e77681ad618f6d` |
| 摄取时间 | `2026-12-28T08:55:57.477736+00:00` |
| 归属层 | `model-interface` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/mistralai_mistral_common/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@4adcee9c2e8b32a8bba89210ecf9bede1bf993ba` |
| 记忆实体 | `external_doc_mistralai_mistral_common_docs_examples_inference_md` |

## 本次变化

- 新增行数 `236`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Inference
- Chat Completion
- Text-only
- pass tokenized.tokens to your favorite model
- print text to visually see tokens
- Image
- pass tokenized.tokens to your favorite image model
- print text to visually see tokens
- Function calling
- pass tokenized.tokens to your favorite agent model
- print text to visually see tokens
- Audio
- pass tokenized.tokens to your favorite audio model
- print text to visually see tokens
- FIM
- pass tokenized.tokens to your favorite model
- print text to visually see tokens
- Audio Transcription
- pass tokenized.tokens to your favorite audio model
- print text to visually see tokens

<details>
<summary>展开完整外部原文</summary>

# Inference

We have a few examples of how to use the library with our models:

- [Chat Completion](#chat-completion)
  - [Text only](#text-only)
  - [Image](#image)
  - [Function calling](#function-calling)
  - [Audio](#audio)
- [Fill-in-the-middle (FIM) Completion](#fim)
- [Audio Transcription](#audio-transcription)

## Chat Completion

### Text-only

```python
from mistral_common.protocol.instruct.chunk import TextChunk
from mistral_common.protocol.instruct.messages import (
    AssistantMessage,
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy, SpecialTokenPolicy
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

repo_id = "mistralai/Mistral-Large-Instruct-2411"
tokenizer = MistralTokenizer.from_hf_hub(repo_id)


messages = [
    UserMessage(content="What is the capital of France?"),
    AssistantMessage(content="The capital of France is Paris."),
    UserMessage(content="And the capital of Spain?"),
]

request = ChatCompletionRequest(messages=messages)
tokenized = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED)

# pass tokenized.tokens to your favorite model
print(tokenized.tokens)

# print text to visually see tokens
print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
```


### Image

```python
from mistral_common.protocol.instruct.chunk import (
    ImageURLChunk,
    TextChunk
)
from mistral_common.protocol.instruct.messages import (
    AssistantMessage,
    SystemMessage,
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy, SpecialTokenPolicy
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

repo_id = "mistralai/Mistral-Small-3.2-24B-Instruct-2506"
tokenizer = MistralTokenizer.from_hf_hub(repo_id)

system_prompt = """You are Mistral Small 3.2, a Large Language Model (LLM) created by Mistral AI, a French startup headquartered in Paris.
You power an AI assistant called Le Chat.
Your knowledge base was last updated on 2023-10-01.
The current date is 03-06-2025. You have the ability to process images."""

messages = [
    SystemMessage(content=system_prompt),
    UserMessage(content="What is the capital of France?"),
    AssistantMessage(content="The capital of France is Paris."),
    UserMessage(content=[TextChunk(text="Does this photo comes from there ?")]),
    UserMessage(
        content=[
            ImageURLChunk(
                image_url="https://upload.wikimedia.org/wikipedia/commons/thumb/4/4b/La_Tour_Eiffel_vue_de_la_Tour_Saint-Jacques%2C_Paris_ao%C3%BBt_2014_%282%29.jpg/1280px-La_Tour_Eiffel_vue_de_la_Tour_Saint-Jacques%2C_Paris_ao%C3%BBt_2014_%282%29.jpg"
            )
        ]
    ),
]
request = ChatCompletionRequest(messages=messages)
tokenized = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED)

# pass tokenized.tokens to your favorite image model
print(tokenized.tokens)
print(tokenized.images)

# print text to visually see tokens
print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
```

### Function calling

```python
from mistral_common.protocol.instruct.chunk import TextChunk
from mistral_common.protocol.instruct.messages import (
    AssistantMessage,
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy, SpecialTokenPolicy
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
from mistral_common.protocol.instruct.tool_calls import Function, Tool

repo_id = "mistralai/Mistral-Small-3.2-24B-Instruct-2506"
tokenizer = MistralTokenizer.from_hf_hub(repo_id)


messages = [UserMessage(content="What is the weather in France like?")]

tool = Tool(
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

request = ChatCompletionRequest(messages=messages, tools=[tool])
tokenized = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED)

# pass tokenized.tokens to your favorite agent model
print(tokenized.tokens)

# print text to visually see tokens
print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
```

### Audio

```py
from mistral_common.protocol.instruct.chunk import TextChunk, AudioChunk
from mistral_common.protocol.instruct.messages import UserMessage, AssistantMessage
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy, SpecialTokenPolicy
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
from mistral_common.tokens.tokenizers.audio import Audio
from huggingface_hub import hf_hub_download

repo_id = "mistralai/Voxtral-Mini-3B-2507"
tokenizer = MistralTokenizer.from_hf_hub(repo_id)

obama_file = hf_hub_download("patrickvonplaten/audio_samples", "obama.mp3", repo_type="dataset")
bcn_file = hf_hub_download("patrickvonplaten/audio_samples", "bcn_weather.mp3", repo_type="dataset")

def file_to_chunk(file: str) -> AudioChunk:
    audio = Audio.from_file(file, strict=False)
    return AudioChunk.from_audio(audio)

text_chunk = TextChunk(text="Which speaker do you prefer between the two? Why? How are they different from each other?")
user_msg = UserMessage(content=[file_to_chunk(obama_file), file_to_chunk(bcn_file), text_chunk]).to_openai()


request = ChatCompletionRequest(messages=[user_msg])
tokenized = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED)

# pass tokenized.tokens to your favorite audio model
print(tokenized.tokens)
print(tokenized.audios)

# print text to visually see tokens
print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
```

## FIM

```python
from mistral_common.tokens.tokenizers.base import SpecialTokenPolicy
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
from mistral_common.protocol.fim.request import FIMRequest

tokenizer = MistralTokenizer.from_hf_hub("mistralai/Codestral-22B-v0.1")

prefix = """def add("""
suffix = """    return sum"""

request = FIMRequest(prompt=prefix, suffix=suffix)

tokenized = tokenizer.encode_fim(request)

# pass tokenized.tokens to your favorite model
print(tokenized.tokens)

# print text to visually see tokens
print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
```


## Audio Transcription

```python
from mistral_common.protocol.transcription.request import TranscriptionRequest
from mistral_common.tokens.tokenizers.audio import Audio
from mistral_common.tokens.tokenizers.base import SpecialTokenPolicy
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

from huggingface_hub import hf_hub_download

repo_id = "mistralai/Voxtral-Mini-3B-2507"
tokenizer = MistralTokenizer.from_hf_hub(repo_id)

obama_file = hf_hub_download("patrickvonplaten/audio_samples", "obama.mp3", repo_type="dataset")
audio = Audio.from_file(obama_file, strict=False)

request = TranscriptionRequest(model=repo_id, audio=audio.to_base64(audio.format), language="en")

tokenized = tokenizer.encode_transcription(request)

# pass tokenized.tokens to your favorite audio model
print(tokenized.tokens)
print(tokenized.audios)

# print text to visually see tokens
print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
```

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ fef25d14da5d3a71acfec42ac9e77681ad618f6d

@@ -0,0 +1,236 @@

+# Inference
+
+We have a few examples of how to use the library with our models:
+
+- [Chat Completion](#chat-completion)
+  - [Text only](#text-only)
+  - [Image](#image)
+  - [Function calling](#function-calling)
+  - [Audio](#audio)
+- [Fill-in-the-middle (FIM) Completion](#fim)
+- [Audio Transcription](#audio-transcription)
+
+## Chat Completion
+
+### Text-only
+
+```python
+from mistral_common.protocol.instruct.chunk import TextChunk
+from mistral_common.protocol.instruct.messages import (
+    AssistantMessage,
+    UserMessage,
+)
+from mistral_common.protocol.instruct.request import ChatCompletionRequest
+from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy, SpecialTokenPolicy
+from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
+
+repo_id = "mistralai/Mistral-Large-Instruct-2411"
+tokenizer = MistralTokenizer.from_hf_hub(repo_id)
+
+
+messages = [
+    UserMessage(content="What is the capital of France?"),
+    AssistantMessage(content="The capital of France is Paris."),
+    UserMessage(content="And the capital of Spain?"),
+]
+
+request = ChatCompletionRequest(messages=messages)
+tokenized = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED)
+
+# pass tokenized.tokens to your favorite model
+print(tokenized.tokens)
+
+# print text to visually see tokens
+print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
+```
+
+
+### Image
+
+```python
+from mistral_common.protocol.instruct.chunk import (
+    ImageURLChunk,
+    TextChunk
+)
+from mistral_common.protocol.instruct.messages import (
+    AssistantMessage,
+    SystemMessage,
+    UserMessage,
+)
+from mistral_common.protocol.instruct.request import ChatCompletionRequest
+from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy, SpecialTokenPolicy
+from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
+
+repo_id = "mistralai/Mistral-Small-3.2-24B-Instruct-2506"
+tokenizer = MistralTokenizer.from_hf_hub(repo_id)
+
+system_prompt = """You are Mistral Small 3.2, a Large Language Model (LLM) created by Mistral AI, a French startup headquartered in Paris.
+You power an AI assistant called Le Chat.
+Your knowledge base was last updated on 2023-10-01.
+The current date is 03-06-2025. You have the ability to process images."""
+
+messages = [
+    SystemMessage(content=system_prompt),
+    UserMessage(content="What is the capital of France?"),
+    AssistantMessage(content="The capital of France is Paris."),
+    UserMessage(content=[TextChunk(text="Does this photo comes from there ?")]),
+    UserMessage(
+        content=[
+            ImageURLChunk(
+                image_url="https://upload.wikimedia.org/wikipedia/commons/thumb/4/4b/La_Tour_Eiffel_vue_de_la_Tour_Saint-Jacques%2C_Paris_ao%C3%BBt_2014_%282%29.jpg/1280px-La_Tour_Eiffel_vue_de_la_Tour_Saint-Jacques%2C_Paris_ao%C3%BBt_2014_%282%29.jpg"
+            )
+        ]
+    ),
+]
+request = ChatCompletionRequest(messages=messages)
+tokenized = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED)
+
+# pass tokenized.tokens to your favorite image model
+print(tokenized.tokens)
+print(tokenized.images)
+
+# print text to visually see tokens
+print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
+```
+
+### Function calling
+
+```python
+from mistral_common.protocol.instruct.chunk import TextChunk
+from mistral_common.protocol.instruct.messages import (
+    AssistantMessage,
+    UserMessage,
+)
+from mistral_common.protocol.instruct.request import ChatCompletionRequest
+from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy, SpecialTokenPolicy
+from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
+from mistral_common.protocol.instruct.tool_calls import Function, Tool
+
+repo_id = "mistralai/Mistral-Small-3.2-24B-Instruct-2506"
+tokenizer = MistralTokenizer.from_hf_hub(repo_id)
+
+
+messages = [UserMessage(content="What is the weather in France like?")]
+
+tool = Tool(
+  function=Function(
+      name="get_current_weather",
+      description="Get the current weather",
+      parameters={
+          "type": "object",
+          "properties": {
+              "location": {
+                  "type": "string",
+                  "description": "The city and state, e.g. San Francisco, CA",
+              },
+              "format": {
+                  "type": "string",
+                  "enum": ["celsius", "fahrenheit"],
+                  "description": "The temperature unit to use. Infer this from the user's location.",
+              },
+          },
+          "required": ["location", "format"],
+      },
+  )
+)
+
+request = ChatCompletionRequest(messages=messages, tools=[tool])
+tokenized = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED)
+
+# pass tokenized.tokens to your favorite agent model
+print(tokenized.tokens)
+
+# print text to visually see tokens
+print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
+```
+
+### Audio
+
+```py
+from mistral_common.protocol.instruct.chunk import TextChunk, AudioChunk
+from mistral_common.protocol.instruct.messages import UserMessage, AssistantMessage
+from mistral_common.protocol.instruct.request import ChatCompletionRequest
+from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy, SpecialTokenPolicy
+from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
+from mistral_common.tokens.tokenizers.audio import Audio
+from huggingface_hub import hf_hub_download
+
+repo_id = "mistralai/Voxtral-Mini-3B-2507"
+tokenizer = MistralTokenizer.from_hf_hub(repo_id)
+
+obama_file = hf_hub_download("patrickvonplaten/audio_samples", "obama.mp3", repo_type="dataset")
+bcn_file = hf_hub_download("patrickvonplaten/audio_samples", "bcn_weather.mp3", repo_type="dataset")
+
+def file_to_chunk(file: str) -> AudioChunk:
+    audio = Audio.from_file(file, strict=False)
+    return AudioChunk.from_audio(audio)
+
+text_chunk = TextChunk(text="Which speaker do you prefer between the two? Why? How are they different from each other?")
+user_msg = UserMessage(content=[file_to_chunk(obama_file), file_to_chunk(bcn_file), text_chunk]).to_openai()
+
+
+request = ChatCompletionRequest(messages=[user_msg])
+tokenized = tokenizer.encode_chat_completion(request, media_encoding_policy=MediaEncodingPolicy.TOKENIZED)
+
+# pass tokenized.tokens to your favorite audio model
+print(tokenized.tokens)
+print(tokenized.audios)
+
+# print text to visually see tokens
+print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
+```
+
+## FIM
+
+```python
+from mistral_common.tokens.tokenizers.base import SpecialTokenPolicy
+from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
+from mistral_common.protocol.fim.request import FIMRequest
+
+tokenizer = MistralTokenizer.from_hf_hub("mistralai/Codestral-22B-v0.1")
+
+prefix = """def add("""
+suffix = """    return sum"""
+
+request = FIMRequest(prompt=prefix, suffix=suffix)
+
+tokenized = tokenizer.encode_fim(request)
+
+# pass tokenized.tokens to your favorite model
+print(tokenized.tokens)
+
+# print text to visually see tokens
+print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
+```
+
+
+## Audio Transcription
+
+```python
+from mistral_common.protocol.transcription.request import TranscriptionRequest
+from mistral_common.tokens.tokenizers.audio import Audio
+from mistral_common.tokens.tokenizers.base import SpecialTokenPolicy
+from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
+
+from huggingface_hub import hf_hub_download
+
+repo_id = "mistralai/Voxtral-Mini-3B-2507"
+tokenizer = MistralTokenizer.from_hf_hub(repo_id)
+
+obama_file = hf_hub_download("patrickvonplaten/audio_samples", "obama.mp3", repo_type="dataset")
+audio = Audio.from_file(obama_file, strict=False)
+
+request = TranscriptionRequest(model=repo_id, audio=audio.to_base64(audio.format), language="en")
+
+tokenized = tokenizer.encode_transcription(request)
+
+# pass tokenized.tokens to your favorite audio model
+print(tokenized.tokens)
+print(tokenized.audios)
+
+# print text to visually see tokens
+print(tokenizer.decode(tokens=tokenized.tokens, special_token_policy=SpecialTokenPolicy.KEEP))
+```
+
+
+
```

</details>
