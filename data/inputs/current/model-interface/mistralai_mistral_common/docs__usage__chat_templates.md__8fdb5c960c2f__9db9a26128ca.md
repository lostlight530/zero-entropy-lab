# mistralai/mistral-common · docs/usage/chat_templates.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [mistralai/mistral-common](https://github.com/mistralai/mistral-common) |
| 来源文件 | [docs/usage/chat_templates.md](https://github.com/mistralai/mistral-common/blob/9db9a26128ca9956cede7d59a5d5d37ae4fea330/docs/usage/chat_templates.md) |
| 来源版本 | `9db9a26128ca9956cede7d59a5d5d37ae4fea330` |
| 来源目录 Tree | `035f9fc5d65c3445a82b3a2e88396e8507b41778` |
| 来源内容 Blob | `8fdb5c960c2f3e205bb09cdb3206f0a0b9cf351d` |
| 摄取时间 | `2026-12-28T08:55:57.850601+00:00` |
| 归属层 | `model-interface` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/mistralai_mistral_common/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@4adcee9c2e8b32a8bba89210ecf9bede1bf993ba` |
| 记忆实体 | `external_doc_mistralai_mistral_common_docs_usage_chat_templates_md` |

## 本次变化

- 新增行数 `105`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Chat templates
- From a tokenizer file
- Render the template
- '<s>[SYSTEM_PROMPT]You are a helpful assistant.[/SYSTEM_PROMPT][INST]Hello, how are you?[/INST]'
- Generation blocks
- Known limitations
- Tool result JSON parsing in v2 and v3 templates
- Without a tokenizer file
- Command line

<details>
<summary>展开完整外部原文</summary>

# Chat templates

`mistral-common` can generate a [Jinja](https://jinja.palletsprojects.com/) chat template for a Mistral tokenizer, such as the `chat_template.jinja` file of a Hugging Face model repository. The template renders OpenAI-format messages to the same prompt text as [MistralTokenizer.encode_chat_completion][mistral_common.tokens.tokenizers.mistral.MistralTokenizer.encode_chat_completion], so libraries that render chat templates, such as Transformers, build the same prompts as `mistral-common`.

## From a tokenizer file

[convert_tokenizer_to_chat_template][mistral_common.integrations.chat_templates.chat_templates.convert_tokenizer_to_chat_template] loads a tokenizer file (`tekken.json` or a SentencePiece `.model.vX` file), detects its version and features (images, audio, thinking, model settings) and returns the matching template:

```python
from huggingface_hub import hf_hub_download

from mistral_common.integrations.chat_templates.chat_templates import convert_tokenizer_to_chat_template

repo_id = "mistralai/Ministral-3-3B-Instruct-2512"
tokenizer_file = hf_hub_download(repo_id=repo_id, filename="tekken.json")

chat_template = convert_tokenizer_to_chat_template(
    tokenizer_file=tokenizer_file, system_prompt="You are a helpful assistant."
)

with open("chat_template.jinja", "w", encoding="utf-8") as f:
    f.write(chat_template)
```

- `system_prompt` is the default system prompt, rendered when the conversation does not start with a system message.
- By default the template reads the BOS and EOS tokens from the `bos_token` and `eos_token` variables. Pass `use_special_token_variables=False` to write them as literals.
- A v11 tokenizer file does not say whether the model thinks with plain `<think>` tags, so plain thinking is enabled for every v11 tokenizer without audio. Pass `plain_thinking_support=False` for a v11 model that does not think.

## Render the template

Render the template with the conversation as `messages` in the OpenAI format, and with `tools`, `bos_token` and `eos_token`. Templates for tokenizers with model settings also read `reasoning_effort` or `response_format`, depending on the settings that the tokenizer configures. For example, with Transformers:

```python
from transformers import PreTrainedTokenizerFast

hf_tokenizer = PreTrainedTokenizerFast.from_pretrained(pretrained_model_name_or_path=repo_id, fix_mistral_regex=True)
hf_tokenizer.apply_chat_template(
    conversation=[{"role": "user", "content": "Hello, how are you?"}], chat_template=chat_template, tokenize=False
)
# '<s>[SYSTEM_PROMPT]You are a helpful assistant.[/SYSTEM_PROMPT][INST]Hello, how are you?[/INST]'
```

For a conversation that `mistral-common` rejects, such as a system message after an assistant message, the template calls `raise_exception` with an error message, here `Unexpected role 'system' after role 'assistant'`. Transformers provides `raise_exception`; with another Jinja engine, define it as a function that raises.

The repository's tests check that Transformers' `apply_chat_template` produces the same tokens as `MistralTokenizer.encode_chat_completion`, and render every template variant with [minijinja](https://github.com/mitsuhiko/minijinja).

## Generation blocks

The template wraps each assistant turn, up to and including its EOS token, in a `{% generation %}` block. Transformers' `apply_chat_template` reads these blocks when you pass `return_assistant_tokens_mask=True`, and returns an `assistant_masks` field that marks the assistant tokens. TRL's `SFTTrainer` uses this mask to train on the assistant tokens only when you set `assistant_only_loss=True` in its `SFTConfig`. The blocks do not change the rendered text.

Jinja engines that do not know the `generation` tag fail to parse the template: plain Jinja2 raises `Encountered unknown tag 'generation'` and minijinja raises `unknown statement generation`. For these engines, generate the template without the blocks:

```python
chat_template = convert_tokenizer_to_chat_template(tokenizer_file=tokenizer_file, use_generation_blocks=False)
```

## Known limitations

### Tool result JSON parsing in v2 and v3 templates

In `v2` and `v3` tokenizers, `mistral-common` parses tool message `content` as JSON (mapping an empty string to `{}`) before embedding it in `[TOOL_RESULTS]` JSON. Because Jinja templates have no built-in `fromjson` filter, generated `v2` and `v3` templates only parse scalar JSON literals that can be represented safely across Jinja runtimes: empty strings (`""` as `{}`), `true`, `false`, `null`, canonical integers, and canonical finite floats.

The following tool result values stay quoted as strings in generated `v2` and `v3` templates instead of matching `mistral-common`'s JSON parsing:

- JSON objects and arrays (for example, `'{"ok": true}'` or `"[1, 2]"`)
- JSON-quoted strings (for example, `'"hello"'`)
- Non-canonical numbers (for example, `"1e3"`, `"1.50"`, `" 4 "`, `"-0"`, `"NaN"`, `"Infinity"`, `"-Infinity"`)

For exact prompt parity when `v2` or `v3` tool results contain structured JSON, use [MistralTokenizer.encode_chat_completion][mistral_common.tokens.tokenizers.mistral.MistralTokenizer.encode_chat_completion] directly (for example, `--tokenizer-mode mistral` in vLLM). Tokenizer versions `v7` and later embed tool results as raw text without JSON parsing and are not affected.

## Without a tokenizer file

[generate_chat_template][mistral_common.integrations.chat_templates.chat_templates.generate_chat_template] builds a template from the tokenizer version and features instead. Every argument except `use_generation_blocks` is required:

```python
from mistral_common.integrations.chat_templates.chat_templates import generate_chat_template
from mistral_common.tokens.tokenizers.base import TokenizerVersion

chat_template = generate_chat_template(
    spm=False,
    tokenizer_version=TokenizerVersion.v7,
    image_support=True,
    audio_support=False,
    thinking_support=False,
    default_system_prompt=None,
    plain_thinking_support=False,
    use_special_token_variables=True,
    model_settings_fields=None,
    reasoning_effort_values=None,
    reasoning_effort_default=None,
)
```

Combinations that no tokenizer supports raise a `ValueError`, for example `spm=True` with v11 or later. See [TemplateConfig][mistral_common.integrations.chat_templates.template_generator.TemplateConfig] for the rules.

## Command line

The repository's [`scripts/generate_chat_template.py`](https://github.com/mistralai/mistral-common/blob/main/scripts/generate_chat_template.py) writes a template to a file, from a tokenizer file or from flags:

```bash
python scripts/generate_chat_template.py --tokenizer_file tekken.json --default_system_prompt "You are a helpful assistant." --saving_path chat_template.jinja
python scripts/generate_chat_template.py --version v7 --image --saving_path chat_template.jinja
```

`--no_generation_blocks` leaves out the generation blocks, `--no_special_token_variables` writes literal BOS and EOS tokens, and `--plain_thinking` or `--no_plain_thinking` set plain thinking support, overriding the v11 detection with `--tokenizer_file`. Run the script with `--help` for all the options.

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 8fdb5c960c2f3e205bb09cdb3206f0a0b9cf351d

@@ -0,0 +1,105 @@

+# Chat templates
+
+`mistral-common` can generate a [Jinja](https://jinja.palletsprojects.com/) chat template for a Mistral tokenizer, such as the `chat_template.jinja` file of a Hugging Face model repository. The template renders OpenAI-format messages to the same prompt text as [MistralTokenizer.encode_chat_completion][mistral_common.tokens.tokenizers.mistral.MistralTokenizer.encode_chat_completion], so libraries that render chat templates, such as Transformers, build the same prompts as `mistral-common`.
+
+## From a tokenizer file
+
+[convert_tokenizer_to_chat_template][mistral_common.integrations.chat_templates.chat_templates.convert_tokenizer_to_chat_template] loads a tokenizer file (`tekken.json` or a SentencePiece `.model.vX` file), detects its version and features (images, audio, thinking, model settings) and returns the matching template:
+
+```python
+from huggingface_hub import hf_hub_download
+
+from mistral_common.integrations.chat_templates.chat_templates import convert_tokenizer_to_chat_template
+
+repo_id = "mistralai/Ministral-3-3B-Instruct-2512"
+tokenizer_file = hf_hub_download(repo_id=repo_id, filename="tekken.json")
+
+chat_template = convert_tokenizer_to_chat_template(
+    tokenizer_file=tokenizer_file, system_prompt="You are a helpful assistant."
+)
+
+with open("chat_template.jinja", "w", encoding="utf-8") as f:
+    f.write(chat_template)
+```
+
+- `system_prompt` is the default system prompt, rendered when the conversation does not start with a system message.
+- By default the template reads the BOS and EOS tokens from the `bos_token` and `eos_token` variables. Pass `use_special_token_variables=False` to write them as literals.
+- A v11 tokenizer file does not say whether the model thinks with plain `<think>` tags, so plain thinking is enabled for every v11 tokenizer without audio. Pass `plain_thinking_support=False` for a v11 model that does not think.
+
+## Render the template
+
+Render the template with the conversation as `messages` in the OpenAI format, and with `tools`, `bos_token` and `eos_token`. Templates for tokenizers with model settings also read `reasoning_effort` or `response_format`, depending on the settings that the tokenizer configures. For example, with Transformers:
+
+```python
+from transformers import PreTrainedTokenizerFast
+
+hf_tokenizer = PreTrainedTokenizerFast.from_pretrained(pretrained_model_name_or_path=repo_id, fix_mistral_regex=True)
+hf_tokenizer.apply_chat_template(
+    conversation=[{"role": "user", "content": "Hello, how are you?"}], chat_template=chat_template, tokenize=False
+)
+# '<s>[SYSTEM_PROMPT]You are a helpful assistant.[/SYSTEM_PROMPT][INST]Hello, how are you?[/INST]'
+```
+
+For a conversation that `mistral-common` rejects, such as a system message after an assistant message, the template calls `raise_exception` with an error message, here `Unexpected role 'system' after role 'assistant'`. Transformers provides `raise_exception`; with another Jinja engine, define it as a function that raises.
+
+The repository's tests check that Transformers' `apply_chat_template` produces the same tokens as `MistralTokenizer.encode_chat_completion`, and render every template variant with [minijinja](https://github.com/mitsuhiko/minijinja).
+
+## Generation blocks
+
+The template wraps each assistant turn, up to and including its EOS token, in a `{% generation %}` block. Transformers' `apply_chat_template` reads these blocks when you pass `return_assistant_tokens_mask=True`, and returns an `assistant_masks` field that marks the assistant tokens. TRL's `SFTTrainer` uses this mask to train on the assistant tokens only when you set `assistant_only_loss=True` in its `SFTConfig`. The blocks do not change the rendered text.
+
+Jinja engines that do not know the `generation` tag fail to parse the template: plain Jinja2 raises `Encountered unknown tag 'generation'` and minijinja raises `unknown statement generation`. For these engines, generate the template without the blocks:
+
+```python
+chat_template = convert_tokenizer_to_chat_template(tokenizer_file=tokenizer_file, use_generation_blocks=False)
+```
+
+## Known limitations
+
+### Tool result JSON parsing in v2 and v3 templates
+
+In `v2` and `v3` tokenizers, `mistral-common` parses tool message `content` as JSON (mapping an empty string to `{}`) before embedding it in `[TOOL_RESULTS]` JSON. Because Jinja templates have no built-in `fromjson` filter, generated `v2` and `v3` templates only parse scalar JSON literals that can be represented safely across Jinja runtimes: empty strings (`""` as `{}`), `true`, `false`, `null`, canonical integers, and canonical finite floats.
+
+The following tool result values stay quoted as strings in generated `v2` and `v3` templates instead of matching `mistral-common`'s JSON parsing:
+
+- JSON objects and arrays (for example, `'{"ok": true}'` or `"[1, 2]"`)
+- JSON-quoted strings (for example, `'"hello"'`)
+- Non-canonical numbers (for example, `"1e3"`, `"1.50"`, `" 4 "`, `"-0"`, `"NaN"`, `"Infinity"`, `"-Infinity"`)
+
+For exact prompt parity when `v2` or `v3` tool results contain structured JSON, use [MistralTokenizer.encode_chat_completion][mistral_common.tokens.tokenizers.mistral.MistralTokenizer.encode_chat_completion] directly (for example, `--tokenizer-mode mistral` in vLLM). Tokenizer versions `v7` and later embed tool results as raw text without JSON parsing and are not affected.
+
+## Without a tokenizer file
+
+[generate_chat_template][mistral_common.integrations.chat_templates.chat_templates.generate_chat_template] builds a template from the tokenizer version and features instead. Every argument except `use_generation_blocks` is required:
+
+```python
+from mistral_common.integrations.chat_templates.chat_templates import generate_chat_template
+from mistral_common.tokens.tokenizers.base import TokenizerVersion
+
+chat_template = generate_chat_template(
+    spm=False,
+    tokenizer_version=TokenizerVersion.v7,
+    image_support=True,
+    audio_support=False,
+    thinking_support=False,
+    default_system_prompt=None,
+    plain_thinking_support=False,
+    use_special_token_variables=True,
+    model_settings_fields=None,
+    reasoning_effort_values=None,
+    reasoning_effort_default=None,
+)
+```
+
+Combinations that no tokenizer supports raise a `ValueError`, for example `spm=True` with v11 or later. See [TemplateConfig][mistral_common.integrations.chat_templates.template_generator.TemplateConfig] for the rules.
+
+## Command line
+
+The repository's [`scripts/generate_chat_template.py`](https://github.com/mistralai/mistral-common/blob/main/scripts/generate_chat_template.py) writes a template to a file, from a tokenizer file or from flags:
+
+```bash
+python scripts/generate_chat_template.py --tokenizer_file tekken.json --default_system_prompt "You are a helpful assistant." --saving_path chat_template.jinja
+python scripts/generate_chat_template.py --version v7 --image --saving_path chat_template.jinja
+```
+
+`--no_generation_blocks` leaves out the generation blocks, `--no_special_token_variables` writes literal BOS and EOS tokens, and `--plain_thinking` or `--no_plain_thinking` set plain thinking support, overriding the v11 detection with `--tokenizer_file`. Run the script with `--help` for all the options.
```

</details>
