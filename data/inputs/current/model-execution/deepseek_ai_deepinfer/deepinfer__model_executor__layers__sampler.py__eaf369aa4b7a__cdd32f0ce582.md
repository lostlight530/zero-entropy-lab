# deepseek-ai/DeepInfer · deepinfer/model_executor/layers/sampler.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) |
| 来源文件 | [deepinfer/model_executor/layers/sampler.py](https://github.com/deepseek-ai/DeepInfer/blob/cdd32f0ce5827ccdb817745d961d27c5353ec61e/deepinfer/model_executor/layers/sampler.py) |
| 来源版本 | `cdd32f0ce5827ccdb817745d961d27c5353ec61e` |
| 来源目录 Tree | `3dfd6052c08a98f39b0202e1422e52e1019e563d` |
| 来源内容 Blob | `eaf369aa4b7aaae005bf66d2aeed52793846aef6` |
| 摄取时间 | `2026-12-28T08:56:02.239811+00:00` |
| 归属层 | `model-execution` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/deepseek_ai_deepinfer/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64` |
| 记忆实体 | `external_doc_deepseek_ai_deepinfer_deepinfer_model_executor_layers_sampler_py` |

## 本次变化

- 新增行数 `83`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- SPDX-License-Identifier: Apache-2.0
- Derived from vLLM; modified by DeepSeek.

<details>
<summary>展开完整外部原文</summary>

# SPDX-License-Identifier: Apache-2.0
# Derived from vLLM; modified by DeepSeek.

"""Coordinate target sampling and MTP draft generation."""

from __future__ import annotations

from typing import TYPE_CHECKING

import torch
import torch.nn as nn

from deepinfer import envs
from deepinfer.model_executor.input_metadata import InputMetadata
from deepinfer.model_executor.layers.target_sampling import TargetSampling
from deepinfer.model_executor.sampling_inputs import MTPDecodeInput, MTPDriverInput, MTPSamplingInput, SamplerInputs
from deepinfer.model_executor.utils import Movable
from deepinfer.sequence import SamplerOutput, SequenceMetadata
from deepinfer.worker.cache_engine import GPUCacheInterface

if TYPE_CHECKING:
    from deepinfer.model_executor.models.mtp.dflash import DFlash


class Sampler(nn.Module):
    """顺序执行 target sampling 和 MTP draft generation。

    NOTE MTP info pool 存在跨 step 的写后读依赖：本轮 verification 读取上一轮 DFlash 写入的 pool；
    二者 cuda graph replay 当前位于同一 stream，执行顺序由 stream 保证。
    """

    def __init__(self, vocab_size: int, max_num_seqs: int, eos_token_id: int = 0) -> None:
        super().__init__()
        self.target_sampling = TargetSampling(vocab_size, max_num_seqs, nn.Identity(), eos_token_id)
        self.mtp_enabled = envs.DEEPINFER_USE_NEXTN_DECODE > 0

    def forward(
        self,
        mtp_module: DFlash | None,
        embedding: torch.Tensor,
        hidden_states: Movable[torch.Tensor],
        sampler_inputs: SamplerInputs,
        main_input_metadata: InputMetadata,
        nextn_kv_caches: GPUCacheInterface | None = None,
        seq_metadata_list: list[SequenceMetadata] | None = None,
    ) -> SamplerOutput:
        output, verified_context = self.target_sampling(
            embedding,
            hidden_states,
            sampler_inputs,
            is_prompt=main_input_metadata.is_prompt,
            req_cnt=main_input_metadata.num_reqs,
            mtp_info_pool=mtp_module.mtp_info_pool if mtp_module is not None else None,
            seq_metadata_list=seq_metadata_list,
        )
        if main_input_metadata.is_prompt or not self.mtp_enabled:
            return output

        assert mtp_module is not None
        driver = None
        if verified_context is not None:
            driver_inputs = sampler_inputs.driver
            assert driver_inputs is not None and driver_inputs.speculative is not None
            driver = MTPDriverInput(
                golden_tokens=verified_context.golden_tokens,
                last_valid_offset=verified_context.last_valid_offset,
                emitted_stop_token=verified_context.emitted_stop_token,
                sampling=MTPSamplingInput(
                    kernel_inputs=driver_inputs.kernel,
                    mtp_info_write_slots=driver_inputs.speculative.mtp_info_write_slots,
                ),
            )
        drafts = mtp_module.decode_forward(
            main_input_metadata=main_input_metadata,
            nextn_kv_caches=nextn_kv_caches,
            decode_input=MTPDecodeInput(first_token_positions=sampler_inputs.decode.mtp_first_token_positions, driver=driver),
        )
        if drafts is not None:
            output.predict_token_ids_gpu = drafts.token_ids
            output.confidence_rates_gpu = drafts.confidence_rates
            # Worker consumes these shared CPU buffers before the next sampler.
            output.predict_tokens = mtp_module.output_cpu.narrow(main_input_metadata.num_reqs)
        return output

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ eaf369aa4b7aaae005bf66d2aeed52793846aef6

@@ -0,0 +1,83 @@

+# SPDX-License-Identifier: Apache-2.0
+# Derived from vLLM; modified by DeepSeek.
+
+"""Coordinate target sampling and MTP draft generation."""
+
+from __future__ import annotations
+
+from typing import TYPE_CHECKING
+
+import torch
+import torch.nn as nn
+
+from deepinfer import envs
+from deepinfer.model_executor.input_metadata import InputMetadata
+from deepinfer.model_executor.layers.target_sampling import TargetSampling
+from deepinfer.model_executor.sampling_inputs import MTPDecodeInput, MTPDriverInput, MTPSamplingInput, SamplerInputs
+from deepinfer.model_executor.utils import Movable
+from deepinfer.sequence import SamplerOutput, SequenceMetadata
+from deepinfer.worker.cache_engine import GPUCacheInterface
+
+if TYPE_CHECKING:
+    from deepinfer.model_executor.models.mtp.dflash import DFlash
+
+
+class Sampler(nn.Module):
+    """顺序执行 target sampling 和 MTP draft generation。
+
+    NOTE MTP info pool 存在跨 step 的写后读依赖：本轮 verification 读取上一轮 DFlash 写入的 pool；
+    二者 cuda graph replay 当前位于同一 stream，执行顺序由 stream 保证。
+    """
+
+    def __init__(self, vocab_size: int, max_num_seqs: int, eos_token_id: int = 0) -> None:
+        super().__init__()
+        self.target_sampling = TargetSampling(vocab_size, max_num_seqs, nn.Identity(), eos_token_id)
+        self.mtp_enabled = envs.DEEPINFER_USE_NEXTN_DECODE > 0
+
+    def forward(
+        self,
+        mtp_module: DFlash | None,
+        embedding: torch.Tensor,
+        hidden_states: Movable[torch.Tensor],
+        sampler_inputs: SamplerInputs,
+        main_input_metadata: InputMetadata,
+        nextn_kv_caches: GPUCacheInterface | None = None,
+        seq_metadata_list: list[SequenceMetadata] | None = None,
+    ) -> SamplerOutput:
+        output, verified_context = self.target_sampling(
+            embedding,
+            hidden_states,
+            sampler_inputs,
+            is_prompt=main_input_metadata.is_prompt,
+            req_cnt=main_input_metadata.num_reqs,
+            mtp_info_pool=mtp_module.mtp_info_pool if mtp_module is not None else None,
+            seq_metadata_list=seq_metadata_list,
+        )
+        if main_input_metadata.is_prompt or not self.mtp_enabled:
+            return output
+
+        assert mtp_module is not None
+        driver = None
+        if verified_context is not None:
+            driver_inputs = sampler_inputs.driver
+            assert driver_inputs is not None and driver_inputs.speculative is not None
+            driver = MTPDriverInput(
+                golden_tokens=verified_context.golden_tokens,
+                last_valid_offset=verified_context.last_valid_offset,
+                emitted_stop_token=verified_context.emitted_stop_token,
+                sampling=MTPSamplingInput(
+                    kernel_inputs=driver_inputs.kernel,
+                    mtp_info_write_slots=driver_inputs.speculative.mtp_info_write_slots,
+                ),
+            )
+        drafts = mtp_module.decode_forward(
+            main_input_metadata=main_input_metadata,
+            nextn_kv_caches=nextn_kv_caches,
+            decode_input=MTPDecodeInput(first_token_positions=sampler_inputs.decode.mtp_first_token_positions, driver=driver),
+        )
+        if drafts is not None:
+            output.predict_token_ids_gpu = drafts.token_ids
+            output.confidence_rates_gpu = drafts.confidence_rates
+            # Worker consumes these shared CPU buffers before the next sampler.
+            output.predict_tokens = mtp_module.output_cpu.narrow(main_input_metadata.num_reqs)
+        return output
```

</details>
