# google-deepmind/gemma · gemma/gm/nn/gemma4/vision/_vision_transformer_test.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [google-deepmind/gemma](https://github.com/google-deepmind/gemma) |
| 来源文件 | [gemma/gm/nn/gemma4/vision/_vision_transformer_test.py](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/gemma/gm/nn/gemma4/vision/_vision_transformer_test.py) |
| 来源版本 | `5249d3f75a803586b8a8a676065ac8d4c5ccd53b` |
| 来源目录 Tree | `d8125761e8882e5c7732e327367c7eabb72b149d` |
| 来源内容 Blob | `c0c126454cf8d70b690889f5dc022e283e4e1e67` |
| 摄取时间 | `2026-12-28T08:55:55.387438+00:00` |
| 归属层 | `model-execution` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/google_deepmind_gemma/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@d645695673349e3947e8e5ae42332d0ac3164cd7` |
| 记忆实体 | `external_doc_google_deepmind_gemma_gemma_gm_nn_gemma4_vision_vision_transformer_test_py` |

## 本次变化

- 新增行数 `95`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Copyright 2026 DeepMind Technologies Limited.
- Licensed under the Apache License, Version 2.0 (the "License");
- you may not use this file except in compliance with the License.
- You may obtain a copy of the License at
- http://www.apache.org/licenses/LICENSE-2.0
- Unless required by applicable law or agreed to in writing, software
- distributed under the License is distributed on an "AS IS" BASIS,
- WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
- See the License for the specific language governing permissions and
- limitations under the License.

<details>
<summary>展开完整外部原文</summary>

# Copyright 2026 DeepMind Technologies Limited.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Tests for Gemma4 vision transformer."""

from gemma.gm.nn.gemma4.vision import _modules
from gemma.gm.nn.gemma4.vision import _transformer
import jax
import jax.numpy as jnp
import numpy as np


def test_vision_block_output_shape():

  batch_size = 3
  seq_len = 16
  d_model = 8

  block = _transformer.VisionBlock(
      d_model=d_model,
      ffw_hidden=d_model * 4,
      num_heads=2,
      num_kv_heads=1,
      key_size=4,
  )

  x = jax.random.uniform(jax.random.PRNGKey(42), [batch_size, seq_len, d_model])
  input_mask = jnp.ones((batch_size, seq_len), dtype=jnp.bool_)
  attn_mask = input_mask[:, :, None] * input_mask[:, None, :]
  positions = jnp.ones((batch_size, seq_len, 2), dtype=jnp.int32)
  params = block.init(jax.random.PRNGKey(42), x, attn_mask, positions)['params']
  output = block.apply({'params': params}, x, attn_mask, positions)[0]

  assert output.shape == (batch_size, seq_len, d_model)


def test_vision_transformer_output_shape():

  batch_size = 3
  seq_len = 16
  d_model = 8

  block = _transformer.VisionTransformer(
      d_model=d_model,
      ffw_hidden=d_model * 4,
      num_heads=2,
      num_layers=1,
  )

  x = jax.random.uniform(jax.random.PRNGKey(42), [batch_size, seq_len, d_model])
  input_mask = jnp.ones((batch_size, seq_len), dtype=jnp.bool_)
  positions = jnp.ones((batch_size, seq_len, 2), dtype=jnp.int32)
  params = block.init(jax.random.PRNGKey(42), x, input_mask, positions)[
      'params'
  ]
  output = block.apply({'params': params}, x, input_mask, positions)

  assert output.shape == (batch_size, seq_len, d_model)  # pyrefly: ignore[missing-attribute]


def test_attention_boolean_mask_ignores_padded_tokens():
  attention = _modules.Attention(
      num_heads=2, num_kv_heads=1, features=8, head_dim=4
  )
  inputs = jax.random.uniform(jax.random.PRNGKey(0), (1, 8, 8))
  mask = jnp.array([[True] * 4 + [False] * 4])
  attn_mask = mask[:, :, None] & mask[:, None, :]
  positions = jnp.ones((1, 8, 2), dtype=jnp.int32)
  params = attention.init(jax.random.PRNGKey(1), inputs, positions, attn_mask)[
      'params'
  ]

  base = np.asarray(
      attention.apply({'params': params}, inputs, positions, attn_mask)
  )
  perturbed = np.asarray(
      attention.apply(
          {'params': params},
          inputs.at[:, 4:, :].add(100.0),
          positions,
          attn_mask,
      )
  )
  np.testing.assert_allclose(base[:, :4], perturbed[:, :4], atol=1e-5)

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ c0c126454cf8d70b690889f5dc022e283e4e1e67

@@ -0,0 +1,95 @@

+# Copyright 2026 DeepMind Technologies Limited.
+#
+# Licensed under the Apache License, Version 2.0 (the "License");
+# you may not use this file except in compliance with the License.
+# You may obtain a copy of the License at
+#
+#     http://www.apache.org/licenses/LICENSE-2.0
+#
+# Unless required by applicable law or agreed to in writing, software
+# distributed under the License is distributed on an "AS IS" BASIS,
+# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
+# See the License for the specific language governing permissions and
+# limitations under the License.
+
+"""Tests for Gemma4 vision transformer."""
+
+from gemma.gm.nn.gemma4.vision import _modules
+from gemma.gm.nn.gemma4.vision import _transformer
+import jax
+import jax.numpy as jnp
+import numpy as np
+
+
+def test_vision_block_output_shape():
+
+  batch_size = 3
+  seq_len = 16
+  d_model = 8
+
+  block = _transformer.VisionBlock(
+      d_model=d_model,
+      ffw_hidden=d_model * 4,
+      num_heads=2,
+      num_kv_heads=1,
+      key_size=4,
+  )
+
+  x = jax.random.uniform(jax.random.PRNGKey(42), [batch_size, seq_len, d_model])
+  input_mask = jnp.ones((batch_size, seq_len), dtype=jnp.bool_)
+  attn_mask = input_mask[:, :, None] * input_mask[:, None, :]
+  positions = jnp.ones((batch_size, seq_len, 2), dtype=jnp.int32)
+  params = block.init(jax.random.PRNGKey(42), x, attn_mask, positions)['params']
+  output = block.apply({'params': params}, x, attn_mask, positions)[0]
+
+  assert output.shape == (batch_size, seq_len, d_model)
+
+
+def test_vision_transformer_output_shape():
+
+  batch_size = 3
+  seq_len = 16
+  d_model = 8
+
+  block = _transformer.VisionTransformer(
+      d_model=d_model,
+      ffw_hidden=d_model * 4,
+      num_heads=2,
+      num_layers=1,
+  )
+
+  x = jax.random.uniform(jax.random.PRNGKey(42), [batch_size, seq_len, d_model])
+  input_mask = jnp.ones((batch_size, seq_len), dtype=jnp.bool_)
+  positions = jnp.ones((batch_size, seq_len, 2), dtype=jnp.int32)
+  params = block.init(jax.random.PRNGKey(42), x, input_mask, positions)[
+      'params'
+  ]
+  output = block.apply({'params': params}, x, input_mask, positions)
+
+  assert output.shape == (batch_size, seq_len, d_model)  # pyrefly: ignore[missing-attribute]
+
+
+def test_attention_boolean_mask_ignores_padded_tokens():
+  attention = _modules.Attention(
+      num_heads=2, num_kv_heads=1, features=8, head_dim=4
+  )
+  inputs = jax.random.uniform(jax.random.PRNGKey(0), (1, 8, 8))
+  mask = jnp.array([[True] * 4 + [False] * 4])
+  attn_mask = mask[:, :, None] & mask[:, None, :]
+  positions = jnp.ones((1, 8, 2), dtype=jnp.int32)
+  params = attention.init(jax.random.PRNGKey(1), inputs, positions, attn_mask)[
+      'params'
+  ]
+
+  base = np.asarray(
+      attention.apply({'params': params}, inputs, positions, attn_mask)
+  )
+  perturbed = np.asarray(
+      attention.apply(
+          {'params': params},
+          inputs.at[:, 4:, :].add(100.0),
+          positions,
+          attn_mask,
+      )
+  )
+  np.testing.assert_allclose(base[:, :4], perturbed[:, :4], atol=1e-5)
```

</details>
