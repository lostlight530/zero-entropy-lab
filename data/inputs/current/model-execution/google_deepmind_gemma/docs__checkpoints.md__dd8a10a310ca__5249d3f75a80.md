# google-deepmind/gemma · docs/checkpoints.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [google-deepmind/gemma](https://github.com/google-deepmind/gemma) |
| 来源文件 | [docs/checkpoints.md](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/docs/checkpoints.md) |
| 来源版本 | `5249d3f75a803586b8a8a676065ac8d4c5ccd53b` |
| 来源目录 Tree | `d8125761e8882e5c7732e327367c7eabb72b149d` |
| 来源内容 Blob | `dd8a10a310cac5df2f3883d90ddd1dcabbc2ebd3` |
| 摄取时间 | `2026-12-28T08:55:52.550900+00:00` |
| 归属层 | `model-execution` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/google_deepmind_gemma/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@d645695673349e3947e8e5ae42332d0ac3164cd7` |
| 记忆实体 | `external_doc_google_deepmind_gemma_docs_checkpoints_md` |

## 本次变化

- 新增行数 `85`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Checkpoints
- Kaggle Hub
- v4
- v3
- v2

<details>
<summary>展开完整外部原文</summary>

# Checkpoints

## Kaggle Hub

Gemma models are available on Kaggle Hub for various formats:

*   [Gemma 4](https://www.kaggle.com/models/google/gemma-4/)
*   [Gemma 3](https://www.kaggle.com/models/google/gemma-3/)
*   [Gemma 2](https://www.kaggle.com/models/google/gemma-2/)
*   [Gemma 1](https://www.kaggle.com/models/google/gemma/)

To manually download the model:

*   Select one of the **Flax** model variations
*   Click the "Download" button to download the model archive
*   Extract the model files from the archive

The archive contains both the model weights and the tokenizer, like:

```
2b/              # Directory containing model weights
tokenizer.model  # Tokenizer
```

To programmatically download the model:

```python
import kagglehub

kagglehub.login()

weights_dir = kagglehub.model_download(f'google/gemma-3/flax/gemma3-4b-it')
```

### v4

NOTE: Gemma 4 Flax checkpoints will be updated on Kaggle when possible.

<section class="zippy" markdown="1">

### v3

| Size | Variant     | Quantized | Name                                     |
| ---- | ----------- | --------- | ---------------------------------------- |
| 1B   | Pre-trained |           | `google/gemma-3/flax/gemma3-1b`          |
:      : (PT)        :           :                                          :
| 4B   | Pre-trained |           | `google/gemma-3/flax/gemma3-4b`          |
:      : (PT)        :           :                                          :
| 12B  | Pre-trained |           | `google/gemma-3/flax/gemma3-12b`         |
:      : (PT)        :           :                                          :
| 27B  | Pre-trained |           | `google/gemma-3/flax/gemma3-27b`         |
:      : (PT)        :           :                                          :
| 1B   | Instruction |           | `google/gemma-3/flax/gemma3-1b-it`       |
:      : Tuned (IT)  :           :                                          :
| 4B   | Instruction |           | `google/gemma-3/flax/gemma3-4b-it`       |
:      : Tuned (IT)  :           :                                          :
| 12B  | Instruction |           | `google/gemma-3/flax/gemma3-12b-it`      |
:      : Tuned (IT)  :           :                                          :
| 27B  | Instruction |           | `google/gemma-3/flax/gemma3-27b-it`      |
:      : Tuned (IT)  :           :                                          :
| 1B   | Instruction | Y         | `google/gemma-3/flax/gemma3-1b-it-int4`  |
:      : Tuned (IT)  :           :                                          :
| 4B   | Instruction | Y         | `google/gemma-3/flax/gemma3-4b-it-int4`  |
:      : Tuned (IT)  :           :                                          :
| 12B  | Instruction | Y         | `google/gemma-3/flax/gemma3-12b-it-int4` |
:      : Tuned (IT)  :           :                                          :
| 27B  | Instruction | Y         | `google/gemma-3/flax/gemma3-27b-it-int4` |
:      : Tuned (IT)  :           :                                          :

</section>

<section class="zippy" markdown="1">

### v2

Size | Variant                | Name
---- | ---------------------- | -----------------------------------
2.6B | Pre-trained (PT)       | `google/gemma-2/flax/gemma2-2b`
9B   | Pre-trained (PT)       | `google/gemma-2/flax/gemma2-9b`
27B  | Pre-trained (PT)       | `google/gemma-2/flax/gemma2-27b`
2.6B | Instruction Tuned (IT) | `google/gemma-2/flax/gemma2-2b-it`
9B   | Instruction Tuned (IT) | `google/gemma-2/flax/gemma2-9b-it`
27B  | Instruction Tuned (IT) | `google/gemma-2/flax/gemma2-27b-it`

</section>

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ dd8a10a310cac5df2f3883d90ddd1dcabbc2ebd3

@@ -0,0 +1,85 @@

+# Checkpoints
+
+## Kaggle Hub
+
+Gemma models are available on Kaggle Hub for various formats:
+
+*   [Gemma 4](https://www.kaggle.com/models/google/gemma-4/)
+*   [Gemma 3](https://www.kaggle.com/models/google/gemma-3/)
+*   [Gemma 2](https://www.kaggle.com/models/google/gemma-2/)
+*   [Gemma 1](https://www.kaggle.com/models/google/gemma/)
+
+To manually download the model:
+
+*   Select one of the **Flax** model variations
+*   Click the "Download" button to download the model archive
+*   Extract the model files from the archive
+
+The archive contains both the model weights and the tokenizer, like:
+
+```
+2b/              # Directory containing model weights
+tokenizer.model  # Tokenizer
+```
+
+To programmatically download the model:
+
+```python
+import kagglehub
+
+kagglehub.login()
+
+weights_dir = kagglehub.model_download(f'google/gemma-3/flax/gemma3-4b-it')
+```
+
+### v4
+
+NOTE: Gemma 4 Flax checkpoints will be updated on Kaggle when possible.
+
+<section class="zippy" markdown="1">
+
+### v3
+
+| Size | Variant     | Quantized | Name                                     |
+| ---- | ----------- | --------- | ---------------------------------------- |
+| 1B   | Pre-trained |           | `google/gemma-3/flax/gemma3-1b`          |
+:      : (PT)        :           :                                          :
+| 4B   | Pre-trained |           | `google/gemma-3/flax/gemma3-4b`          |
+:      : (PT)        :           :                                          :
+| 12B  | Pre-trained |           | `google/gemma-3/flax/gemma3-12b`         |
+:      : (PT)        :           :                                          :
+| 27B  | Pre-trained |           | `google/gemma-3/flax/gemma3-27b`         |
+:      : (PT)        :           :                                          :
+| 1B   | Instruction |           | `google/gemma-3/flax/gemma3-1b-it`       |
+:      : Tuned (IT)  :           :                                          :
+| 4B   | Instruction |           | `google/gemma-3/flax/gemma3-4b-it`       |
+:      : Tuned (IT)  :           :                                          :
+| 12B  | Instruction |           | `google/gemma-3/flax/gemma3-12b-it`      |
+:      : Tuned (IT)  :           :                                          :
+| 27B  | Instruction |           | `google/gemma-3/flax/gemma3-27b-it`      |
+:      : Tuned (IT)  :           :                                          :
+| 1B   | Instruction | Y         | `google/gemma-3/flax/gemma3-1b-it-int4`  |
+:      : Tuned (IT)  :           :                                          :
+| 4B   | Instruction | Y         | `google/gemma-3/flax/gemma3-4b-it-int4`  |
+:      : Tuned (IT)  :           :                                          :
+| 12B  | Instruction | Y         | `google/gemma-3/flax/gemma3-12b-it-int4` |
+:      : Tuned (IT)  :           :                                          :
+| 27B  | Instruction | Y         | `google/gemma-3/flax/gemma3-27b-it-int4` |
+:      : Tuned (IT)  :           :                                          :
+
+</section>
+
+<section class="zippy" markdown="1">
+
+### v2
+
+Size | Variant                | Name
+---- | ---------------------- | -----------------------------------
+2.6B | Pre-trained (PT)       | `google/gemma-2/flax/gemma2-2b`
+9B   | Pre-trained (PT)       | `google/gemma-2/flax/gemma2-9b`
+27B  | Pre-trained (PT)       | `google/gemma-2/flax/gemma2-27b`
+2.6B | Instruction Tuned (IT) | `google/gemma-2/flax/gemma2-2b-it`
+9B   | Instruction Tuned (IT) | `google/gemma-2/flax/gemma2-9b-it`
+27B  | Instruction Tuned (IT) | `google/gemma-2/flax/gemma2-27b-it`
+
+</section>
```

</details>
