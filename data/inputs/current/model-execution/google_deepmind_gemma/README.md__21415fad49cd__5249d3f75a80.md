# google-deepmind/gemma · README.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [google-deepmind/gemma](https://github.com/google-deepmind/gemma) |
| 来源文件 | [README.md](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/README.md) |
| 来源版本 | `5249d3f75a803586b8a8a676065ac8d4c5ccd53b` |
| 来源目录 Tree | `d8125761e8882e5c7732e327367c7eabb72b149d` |
| 来源内容 Blob | `21415fad49cd6af0db5e52261ed95caf102d7f7b` |
| 摄取时间 | `2026-12-28T08:55:52.241163+00:00` |
| 归属层 | `model-execution` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/google_deepmind_gemma/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@d645695673349e3947e8e5ae42332d0ac3164cd7` |
| 记忆实体 | `external_doc_google_deepmind_gemma_readme_md` |

## 本次变化

- 新增行数 `99`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Gemma
- Installation
- Examples
- Model and parameters (Gemma 4)
- Example of multi-turn conversation
- Learn more about Gemma
- Downloading the models
- System Requirements
- Contributing

<details>
<summary>展开完整外部原文</summary>

# Gemma

[![Unittests](https://github.com/google-deepmind/gemma/actions/workflows/pytest_and_autopublish.yml/badge.svg)](https://github.com/google-deepmind/gemma/actions/workflows/pytest_and_autopublish.yml)
[![PyPI version](https://badge.fury.io/py/gemma.svg)](https://badge.fury.io/py/gemma)
[![Documentation Status](https://readthedocs.org/projects/gemma-llm/badge/?version=latest)](https://gemma-llm.readthedocs.io/en/latest/?badge=latest)

[Gemma](https://ai.google.dev/gemma) is a family of open-weights Large Language
Model (LLM) by [Google DeepMind](https://deepmind.google/), based on Gemini
research and technology.

This repository contains the implementation of the
[`gemma`](https://pypi.org/project/gemma/) PyPI package. A
[JAX](https://github.com/jax-ml/jax) library to use and fine-tune Gemma.

For examples and use cases, see our
[documentation](https://gemma-llm.readthedocs.io/). Please
report issues and feedback in
[our GitHub](https://github.com/google-deepmind/gemma/issues).

### Installation

1.  Install JAX for CPU, GPU or TPU. Follow the instructions on
    [the JAX website](https://jax.readthedocs.io/en/latest/installation.html).
1.  Run

    ```sh
    pip install gemma
    ```

### Examples

Here is a minimal example to have a multi-turn, multi-modal conversation with
Gemma:

```python
from gemma import gm

# Model and parameters (Gemma 4)
model = gm.nn.Gemma4_E4B()
params = gm.ckpts.load_params(gm.ckpts.CheckpointPath.GEMMA4_E4B_IT)

# Example of multi-turn conversation
sampler = gm.text.ChatSampler(
    model=model,
    params=params,
    multi_turn=True,
)

prompt = """Which of the 2 images do you prefer ?

Image 1: <|image|>
Image 2: <|image|>

Write your answer as a poem."""
out0 = sampler.chat(prompt, images=[image1, image2])

out1 = sampler.chat('What about the other image ?')
```

The same `ChatSampler` API works with all Gemma versions (2, 3, 3n, 4).

Our documentation contains various Colabs and tutorials, including:

* [Sampling](https://gemma-llm.readthedocs.io/en/latest/colab_sampling.html)
* [Multi-modal](https://gemma-llm.readthedocs.io/en/latest/colab_multimodal.html)
* [Fine-tuning](https://gemma-llm.readthedocs.io/en/latest/colab_finetuning.html)
* [LoRA](https://gemma-llm.readthedocs.io/en/latest/colab_lora_sampling.html)
* ...

Additionally, our
[examples/](https://github.com/google-deepmind/gemma/tree/main/examples) folder
contain additional scripts to fine-tune and sample with Gemma.

### Learn more about Gemma

* To use this library: [Gemma documentation](https://gemma-llm.readthedocs.io/)
* Technical reports for metrics and model capabilities:
  * [Gemma 1](https://goo.gle/GemmaReport)
  * [Gemma 2](https://goo.gle/gemma2report)
  * [Gemma 3](https://storage.googleapis.com/deepmind-media/gemma/Gemma3Report.pdf)
  * [Gemma 4](https://ai.google.dev/gemma/docs/core/model_card_4)
* Other Gemma implementations and doc on the
  [Gemma ecosystem](https://ai.google.dev/gemma/docs)

### Downloading the models

To download the model weights. See
[our documentation](https://gemma-llm.readthedocs.io/en/latest/checkpoints.html).

### System Requirements

Gemma can run on a CPU, GPU and TPU. For GPU, we recommend 8GB+ RAM on GPU for
The 2B checkpoint and 24GB+ RAM on GPU are used for the 7B checkpoint.

### Contributing

We welcome contributions! Please read our [Contributing Guidelines](./CONTRIBUTING.md) before submitting a pull request.

*This is not an official Google product.*

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 21415fad49cd6af0db5e52261ed95caf102d7f7b

@@ -0,0 +1,99 @@

+# Gemma
+
+[![Unittests](https://github.com/google-deepmind/gemma/actions/workflows/pytest_and_autopublish.yml/badge.svg)](https://github.com/google-deepmind/gemma/actions/workflows/pytest_and_autopublish.yml)
+[![PyPI version](https://badge.fury.io/py/gemma.svg)](https://badge.fury.io/py/gemma)
+[![Documentation Status](https://readthedocs.org/projects/gemma-llm/badge/?version=latest)](https://gemma-llm.readthedocs.io/en/latest/?badge=latest)
+
+[Gemma](https://ai.google.dev/gemma) is a family of open-weights Large Language
+Model (LLM) by [Google DeepMind](https://deepmind.google/), based on Gemini
+research and technology.
+
+This repository contains the implementation of the
+[`gemma`](https://pypi.org/project/gemma/) PyPI package. A
+[JAX](https://github.com/jax-ml/jax) library to use and fine-tune Gemma.
+
+For examples and use cases, see our
+[documentation](https://gemma-llm.readthedocs.io/). Please
+report issues and feedback in
+[our GitHub](https://github.com/google-deepmind/gemma/issues).
+
+### Installation
+
+1.  Install JAX for CPU, GPU or TPU. Follow the instructions on
+    [the JAX website](https://jax.readthedocs.io/en/latest/installation.html).
+1.  Run
+
+    ```sh
+    pip install gemma
+    ```
+
+### Examples
+
+Here is a minimal example to have a multi-turn, multi-modal conversation with
+Gemma:
+
+```python
+from gemma import gm
+
+# Model and parameters (Gemma 4)
+model = gm.nn.Gemma4_E4B()
+params = gm.ckpts.load_params(gm.ckpts.CheckpointPath.GEMMA4_E4B_IT)
+
+# Example of multi-turn conversation
+sampler = gm.text.ChatSampler(
+    model=model,
+    params=params,
+    multi_turn=True,
+)
+
+prompt = """Which of the 2 images do you prefer ?
+
+Image 1: <|image|>
+Image 2: <|image|>
+
+Write your answer as a poem."""
+out0 = sampler.chat(prompt, images=[image1, image2])
+
+out1 = sampler.chat('What about the other image ?')
+```
+
+The same `ChatSampler` API works with all Gemma versions (2, 3, 3n, 4).
+
+Our documentation contains various Colabs and tutorials, including:
+
+* [Sampling](https://gemma-llm.readthedocs.io/en/latest/colab_sampling.html)
+* [Multi-modal](https://gemma-llm.readthedocs.io/en/latest/colab_multimodal.html)
+* [Fine-tuning](https://gemma-llm.readthedocs.io/en/latest/colab_finetuning.html)
+* [LoRA](https://gemma-llm.readthedocs.io/en/latest/colab_lora_sampling.html)
+* ...
+
+Additionally, our
+[examples/](https://github.com/google-deepmind/gemma/tree/main/examples) folder
+contain additional scripts to fine-tune and sample with Gemma.
+
+### Learn more about Gemma
+
+* To use this library: [Gemma documentation](https://gemma-llm.readthedocs.io/)
+* Technical reports for metrics and model capabilities:
+  * [Gemma 1](https://goo.gle/GemmaReport)
+  * [Gemma 2](https://goo.gle/gemma2report)
+  * [Gemma 3](https://storage.googleapis.com/deepmind-media/gemma/Gemma3Report.pdf)
+  * [Gemma 4](https://ai.google.dev/gemma/docs/core/model_card_4)
+* Other Gemma implementations and doc on the
+  [Gemma ecosystem](https://ai.google.dev/gemma/docs)
+
+### Downloading the models
+
+To download the model weights. See
+[our documentation](https://gemma-llm.readthedocs.io/en/latest/checkpoints.html).
+
+### System Requirements
+
+Gemma can run on a CPU, GPU and TPU. For GPU, we recommend 8GB+ RAM on GPU for
+The 2B checkpoint and 24GB+ RAM on GPU are used for the 7B checkpoint.
+
+### Contributing
+
+We welcome contributions! Please read our [Contributing Guidelines](./CONTRIBUTING.md) before submitting a pull request.
+
+*This is not an official Google product.*
```

</details>
