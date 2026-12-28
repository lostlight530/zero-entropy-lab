# mistralai/mistral-common · docs/usage/tokenizers.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [mistralai/mistral-common](https://github.com/mistralai/mistral-common) |
| 来源文件 | [docs/usage/tokenizers.md](https://github.com/mistralai/mistral-common/blob/9db9a26128ca9956cede7d59a5d5d37ae4fea330/docs/usage/tokenizers.md) |
| 来源版本 | `9db9a26128ca9956cede7d59a5d5d37ae4fea330` |
| 来源目录 Tree | `035f9fc5d65c3445a82b3a2e88396e8507b41778` |
| 来源内容 Blob | `cbf355c39d27c471b0470abe0e1ff5f509e20874` |
| 摄取时间 | `2026-12-28T08:55:59.084624+00:00` |
| 归属层 | `model-interface` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/mistralai_mistral_common/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@4adcee9c2e8b32a8bba89210ecf9bede1bf993ba` |
| 记忆实体 | `external_doc_mistralai_mistral_common_docs_usage_tokenizers_md` |

## 本次变化

- 新增行数 `85`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Tokenizers
- How do we perform tokenization ?
- Tokenizer
- [1, 3, 22177, 1044, 2606, 1584, 1636, 1063, 4]
- [1, 4444, 1122, 16058, 3569, 2033, 1639, 2]
- Special tokens

<details>
<summary>展开完整外部原文</summary>

# Tokenizers

## How do we perform tokenization ?

Tokenization is the process of converting a sequence of characters into a sequence of tokens. To dive deeper into the tokenization process, you can read the [tokenization guide](https://docs.mistral.ai/guides/tokenization/) on our website.

Historically, we based our tokenizers on the following libraries:

- [**SentencePiece**](https://github.com/google/sentencepiece): we moved from this library to the one below.  
- [**tiktoken**](https://github.com/openai/tiktoken): we use this library for our **tekken** tokenizers. It is more efficient for multilingual tokenization.

## Tokenizer

For our releases, we provide a tokenizer file that you can use to load a tokenizer. If the tokenizer is based on the `tiktoken` library, the file is generally named `tekken.json`. Here is how you could load the [Mistral Small 3.1 Instruct](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503)'s tokenizer:

```python
from mistral_common.protocol.instruct.messages import UserMessage
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

tokenizer = MistralTokenizer.from_hf_hub("mistralai/Mistral-Small-3.1-24B-Instruct-2503", token="your_hf_token")

chat_completion = ChatCompletionRequest(
    messages=[
        UserMessage(role="user", content="Hello, how are you?"),
    ]
)
tokenizer.encode_chat_completion(chat_completion, media_encoding_policy=MediaEncodingPolicy.TOKENIZED).tokens
# [1, 3, 22177, 1044, 2606, 1584, 1636, 1063, 4]
```

We provide three layer of abstraction for our tokenizers:

- [Tekkenizer][mistral_common.tokens.tokenizers.tekken.Tekkenizer] or [SentencePieceTokenizer][mistral_common.tokens.tokenizers.sentencepiece.SentencePieceTokenizer]: raw tokenizers to handle raw data to convert them into ids and vice versa.
- [InstructTokenizer][mistral_common.tokens.tokenizers.base.InstructTokenizer]: instruct tokenizers that wrap the raw tokenizers to add several helper methods for the different tasks (chat completion or FIM). They are versioned.
- [MistralTokenizer][mistral_common.tokens.tokenizers.mistral.MistralTokenizer]: mistral tokenizers that validate the requests, see [requests section](./requests.md), and call the instruct tokenizers.

For instance, you can directly load the [Tekkenizer][mistral_common.tokens.tokenizers.tekken.Tekkenizer]:

```python
from huggingface_hub import hf_hub_download

from mistral_common.tokens.tokenizers.tekken  import Tekkenizer

model_id = "mistralai/Devstral-Small-2505"
tekken_file = hf_hub_download(repo_id=model_id, filename="tekken.json", token="your_hf_token")

tokenizer = Tekkenizer.from_file(tekken_file)
tokenizer.encode("Plz tekkenize me", bos=True, eos=True)
# [1, 4444, 1122, 16058, 3569, 2033, 1639, 2]
```

See the [Examples section](../examples/inference.md) for examples on how to use the tokenizers with our models.

## Special tokens

Special tokens are tokens that have a special meaning for the model. They are used to mark the beginning or end of a sequence, an image, tools, etc. For example, in the [Mistral Small 3.1 Instruct](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) tokenizer, some special tokens include:

- `<s>`: Beginning of a sequence
- `</s>`: End of a sequence
- `[INST]`: Beginning of an instruction
- `[/INST]`: End of an instruction
- `[TOOL_CALLS]`: Beginning of a tool call
- `[IMG]`: Content of an image
- `[IMG_BREAK]`: End of a row in an image
- `[IMG_END]`: End of an image
- ...

These tokens are defined in the tokenizer configuration file (recommended) or at instantiation for the [Tekkenizer][mistral_common.tokens.tokenizers.tekken.Tekkenizer] (deprecated).

In `mistral-common`, special tokens are never encoded directly. This means that:

```python
tokenizer.encode("<s>")
```

will not return the ID of the `<s>` token. Instead, it will return a list of IDs corresponding to the tokenization of the string `"<s>"`. The special token IDs are added directly to the sequence of IDs when encoding the [requests](requests.md).

To add new tokens to the tokenizer and use them correctly, you need to:

1. Add the tokens to the tokenizer configuration file.
2. Include the special token IDs in the input IDs when encoding requests.

We are open to suggestions for improvement. Please open an [issue](https://github.com/mistralai/mistral-common/issues) if you have any feedback.

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ cbf355c39d27c471b0470abe0e1ff5f509e20874

@@ -0,0 +1,85 @@

+# Tokenizers
+
+## How do we perform tokenization ?
+
+Tokenization is the process of converting a sequence of characters into a sequence of tokens. To dive deeper into the tokenization process, you can read the [tokenization guide](https://docs.mistral.ai/guides/tokenization/) on our website.
+
+Historically, we based our tokenizers on the following libraries:
+
+- [**SentencePiece**](https://github.com/google/sentencepiece): we moved from this library to the one below.  
+- [**tiktoken**](https://github.com/openai/tiktoken): we use this library for our **tekken** tokenizers. It is more efficient for multilingual tokenization.
+
+## Tokenizer
+
+For our releases, we provide a tokenizer file that you can use to load a tokenizer. If the tokenizer is based on the `tiktoken` library, the file is generally named `tekken.json`. Here is how you could load the [Mistral Small 3.1 Instruct](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503)'s tokenizer:
+
+```python
+from mistral_common.protocol.instruct.messages import UserMessage
+from mistral_common.protocol.instruct.request import ChatCompletionRequest
+from mistral_common.tokens.tokenizers.base import MediaEncodingPolicy
+from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
+
+tokenizer = MistralTokenizer.from_hf_hub("mistralai/Mistral-Small-3.1-24B-Instruct-2503", token="your_hf_token")
+
+chat_completion = ChatCompletionRequest(
+    messages=[
+        UserMessage(role="user", content="Hello, how are you?"),
+    ]
+)
+tokenizer.encode_chat_completion(chat_completion, media_encoding_policy=MediaEncodingPolicy.TOKENIZED).tokens
+# [1, 3, 22177, 1044, 2606, 1584, 1636, 1063, 4]
+```
+
+We provide three layer of abstraction for our tokenizers:
+
+- [Tekkenizer][mistral_common.tokens.tokenizers.tekken.Tekkenizer] or [SentencePieceTokenizer][mistral_common.tokens.tokenizers.sentencepiece.SentencePieceTokenizer]: raw tokenizers to handle raw data to convert them into ids and vice versa.
+- [InstructTokenizer][mistral_common.tokens.tokenizers.base.InstructTokenizer]: instruct tokenizers that wrap the raw tokenizers to add several helper methods for the different tasks (chat completion or FIM). They are versioned.
+- [MistralTokenizer][mistral_common.tokens.tokenizers.mistral.MistralTokenizer]: mistral tokenizers that validate the requests, see [requests section](./requests.md), and call the instruct tokenizers.
+
+For instance, you can directly load the [Tekkenizer][mistral_common.tokens.tokenizers.tekken.Tekkenizer]:
+
+```python
+from huggingface_hub import hf_hub_download
+
+from mistral_common.tokens.tokenizers.tekken  import Tekkenizer
+
+model_id = "mistralai/Devstral-Small-2505"
+tekken_file = hf_hub_download(repo_id=model_id, filename="tekken.json", token="your_hf_token")
+
+tokenizer = Tekkenizer.from_file(tekken_file)
+tokenizer.encode("Plz tekkenize me", bos=True, eos=True)
+# [1, 4444, 1122, 16058, 3569, 2033, 1639, 2]
+```
+
+See the [Examples section](../examples/inference.md) for examples on how to use the tokenizers with our models.
+
+## Special tokens
+
+Special tokens are tokens that have a special meaning for the model. They are used to mark the beginning or end of a sequence, an image, tools, etc. For example, in the [Mistral Small 3.1 Instruct](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) tokenizer, some special tokens include:
+
+- `<s>`: Beginning of a sequence
+- `</s>`: End of a sequence
+- `[INST]`: Beginning of an instruction
+- `[/INST]`: End of an instruction
+- `[TOOL_CALLS]`: Beginning of a tool call
+- `[IMG]`: Content of an image
+- `[IMG_BREAK]`: End of a row in an image
+- `[IMG_END]`: End of an image
+- ...
+
+These tokens are defined in the tokenizer configuration file (recommended) or at instantiation for the [Tekkenizer][mistral_common.tokens.tokenizers.tekken.Tekkenizer] (deprecated).
+
+In `mistral-common`, special tokens are never encoded directly. This means that:
+
+```python
+tokenizer.encode("<s>")
+```
+
+will not return the ID of the `<s>` token. Instead, it will return a list of IDs corresponding to the tokenization of the string `"<s>"`. The special token IDs are added directly to the sequence of IDs when encoding the [requests](requests.md).
+
+To add new tokens to the tokenizer and use them correctly, you need to:
+
+1. Add the tokens to the tokenizer configuration file.
+2. Include the special token IDs in the input IDs when encoding requests.
+
+We are open to suggestions for improvement. Please open an [issue](https://github.com/mistralai/mistral-common/issues) if you have any feedback.
```

</details>
