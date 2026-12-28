# google-deepmind/gemma · gemma/gm/nn/gemma4/README.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [google-deepmind/gemma](https://github.com/google-deepmind/gemma) |
| 来源文件 | [gemma/gm/nn/gemma4/README.md](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/gemma/gm/nn/gemma4/README.md) |
| 来源版本 | `5249d3f75a803586b8a8a676065ac8d4c5ccd53b` |
| 来源目录 Tree | `d8125761e8882e5c7732e327367c7eabb72b149d` |
| 来源内容 Blob | `a7f8b6e632f99f01f0fe3291520283df182eb184` |
| 摄取时间 | `2026-12-28T08:55:52.850330+00:00` |
| 归属层 | `model-execution` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/google_deepmind_gemma/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@d645695673349e3947e8e5ae42332d0ac3164cd7` |
| 记忆实体 | `external_doc_google_deepmind_gemma_gemma_gm_nn_gemma4_readme_md` |

## 本次变化

- 新增行数 `24`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Gemma 4
- Model and parameters
- Example of multi-turn conversation

<details>
<summary>展开完整外部原文</summary>

# Gemma 4

Open-source JAX implementation of the Gemma 4 model.

To use the model:

```
from gemma import gm

# Model and parameters
model = gm.nn.Gemma4_E2B()
params = gm.ckpts.load_params(gm.ckpts.CheckpointPath.GEMMA4_E2B_IT)

# Example of multi-turn conversation
sampler = gm.text.ChatSampler(
    model=model,
    params=params,
    multi_turn=True,
)

prompt = """What's the capital of France?"""
out = sampler.chat(prompt)
print(out)
```

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ a7f8b6e632f99f01f0fe3291520283df182eb184

@@ -0,0 +1,24 @@

+# Gemma 4
+
+Open-source JAX implementation of the Gemma 4 model.
+
+To use the model:
+
+```
+from gemma import gm
+
+# Model and parameters
+model = gm.nn.Gemma4_E2B()
+params = gm.ckpts.load_params(gm.ckpts.CheckpointPath.GEMMA4_E2B_IT)
+
+# Example of multi-turn conversation
+sampler = gm.text.ChatSampler(
+    model=model,
+    params=params,
+    multi_turn=True,
+)
+
+prompt = """What's the capital of France?"""
+out = sampler.chat(prompt)
+print(out)
+```
```

</details>
