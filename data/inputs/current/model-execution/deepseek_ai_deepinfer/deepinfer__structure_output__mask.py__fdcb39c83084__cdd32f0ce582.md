# deepseek-ai/DeepInfer · deepinfer/structure_output/mask.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) |
| 来源文件 | [deepinfer/structure_output/mask.py](https://github.com/deepseek-ai/DeepInfer/blob/cdd32f0ce5827ccdb817745d961d27c5353ec61e/deepinfer/structure_output/mask.py) |
| 来源版本 | `cdd32f0ce5827ccdb817745d961d27c5353ec61e` |
| 来源目录 Tree | `3dfd6052c08a98f39b0202e1422e52e1019e563d` |
| 来源内容 Blob | `fdcb39c83084b3dc9097ab20b7f711e1dbef76bb` |
| 摄取时间 | `2026-12-28T08:56:03.848823+00:00` |
| 归属层 | `model-execution` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/deepseek_ai_deepinfer/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64` |
| 记忆实体 | `external_doc_deepseek_ai_deepinfer_deepinfer_structure_output_mask_py` |

## 本次变化

- 新增行数 `167`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

"""Structured-output mask buffers, request preparation, and host-read synchronization."""

from __future__ import annotations

import torch
import torch.nn as nn

from deepinfer import envs
from deepinfer._C.engine import prepare_so_rows  # pyright: ignore[reportMissingModuleSource]
from deepinfer.logger import init_logger
from deepinfer.model_executor.sampling_inputs import SamplerInputs
from deepinfer.sequence import SequenceMetadata
from deepinfer.timer import cpu_timer

logger = init_logger(__name__)


class SoMaskBuffer(nn.Module):
    """Own reusable CPU masks; apply kernels read the bitmask directly.

    Registered buffers share the model lifetime. SO bitmasks are separate
    from the fixed blacklist token IDs, which are applied with index_fill_.
    Rows are indexed by gathered sampling token. Inactive rows may retain stale
    bitmasks and must not be read by kernels.
    """

    bitmask: torch.Tensor | None  # [capacity, ceil(vocab_size / 32)], int32, pinned CPU
    row_mask: torch.Tensor | None  # [capacity], bool, pinned CPU

    def __init__(self, vocab_size: int, max_num_seqs: int, nextn: int) -> None:
        super().__init__()
        self.vocab_size = vocab_size
        # Prefill uses one row per request; decode uses at most nextn + 1.
        self.capacity = max_num_seqs * (nextn + 1)
        self.register_buffer("bitmask", None, persistent=False)
        self.register_buffer("row_mask", None, persistent=False)
        self.read_done: torch.cuda.Event | None = None
        self.pending_read: torch.cuda.Event | None = None
        self.register_buffer("blacklist", None, persistent=False)
        if blacklist := envs.DEEPINFER_DECODE_TOKEN_BLACKLIST:
            from deepinfer.model_executor.utils import parse_values

            values = parse_values(blacklist, 0, self.vocab_size - 1, env_key="DEEPINFER_DECODE_TOKEN_BLACKLIST")
            self.blacklist = torch.tensor(values, dtype=torch.long).cuda()

    def allocate(self) -> None:
        """Allocate pinned source buffers and host-read completion event once."""
        if self.bitmask is not None:
            return
        self.bitmask = torch.full((self.capacity, (self.vocab_size + 31) // 32), -1, dtype=torch.int32, device="cpu", pin_memory=True)
        self.row_mask = torch.zeros(self.capacity, dtype=torch.bool, device="cpu", pin_memory=True)
        self.read_done = torch.cuda.Event()

    def reset(self) -> None:
        """Reset row controls, including padding; inactive bitmasks need no fill."""
        assert self.row_mask is not None
        self.row_mask.zero_()

    def record_read(self) -> None:
        """Record eager completion after apply; graph replay records its own event."""
        assert self.read_done is not None
        self.read_done.record(torch.cuda.current_stream())
        self.pending_read = self.read_done

    def wait_for_read(self) -> None:
        """Wait for the last device reader before CPU matchers overwrite masks."""
        if self.pending_read is not None:
            # Normally already completed by worker's previous sample_end event.
            if not self.pending_read.query():
                self.pending_read.synchronize()
            self.pending_read = None

    @cpu_timer.record("prepare_so_masks")  # _get_so_mask
    def prepare_so_masks(
        self,
        sampler_inputs: SamplerInputs,
        seq_metadata_list: list[SequenceMetadata] | None,
        *,
        is_prompt: bool,
    ) -> list[int] | None:
        """Advance matchers, fill pinned masks, and return native-layout SO status.

        Reset all row controls, including padding. Inactive bitmasks need no fill.
        No GPU tensor values are read back.
        """
        self.wait_for_read()
        self.reset()
        total_q = sampler_inputs.selected_token_indices.numel()
        assert 0 <= total_q <= self.capacity
        if seq_metadata_list is None:
            return None
        so_rows = prepare_so_rows(seq_metadata_list)
        if so_rows is None:
            return None
        assert self.bitmask is not None and self.row_mask is not None
        bitmask = self.bitmask[:total_q]
        row_mask = self.row_mask[:total_q]
        active, so_status = so_rows
        row_starts = []
        if not is_prompt:
            offset = 0
            for seq_metadata in seq_metadata_list:
                row_starts.append(offset)
                offset += seq_metadata.seqlen_q
            assert offset == total_q

        def update_so_status(idx: int, seq_metadata: SequenceMetadata, row_base: int, length: int) -> None:
            if seq_metadata.last_output_token == -1:  # ignore chunked prefill
                return
            matcher = seq_metadata.so_matcher
            if matcher is None:
                logger.warning("[SO] seq_metadata.so_matcher is None, killing request %s", seq_metadata.request_id)
                so_status[idx] = -1
                return

            if matcher.is_aborted():
                # Compilation timeout or runtime error
                so_status[idx] = -1
                return
            try:
                if so_status[idx] == 2:
                    for token in seq_metadata.last_accepted_token + [seq_metadata.last_output_token]:
                        if not matcher.accept_token(token):
                            if token == matcher.eos_token_id:
                                matcher.set_aborted("SO matcher rejected EOS")
                                so_status[idx] = -1
                                return
                            raise RuntimeError(f"matcher rejected step token {token}, upstream invariant broken")
                elif so_status[idx] == 1:
                    so_status[idx] = 2
                else:
                    raise RuntimeError(f"unexpected so_status {so_status[idx]}")

                if matcher.constrained():
                    mask_filled = matcher.fill_vocab_mask(bitmask, row_base)
                    assert mask_filled, "填充 so mask 失败"
                    row_mask[row_base] = True

                num_accepted_steps = 0
                for k, draft_token in enumerate(seq_metadata.last_next_n_token):
                    if matcher.accept_token(draft_token):
                        if k + 1 < length and matcher.constrained():
                            mask_filled = matcher.fill_vocab_mask(bitmask, row_base + k + 1)
                            assert mask_filled, f"填充第 {k + 1} 步 draft so mask 失败"
                            row_mask[row_base + k + 1] = True
                        num_accepted_steps += 1
                    else:
                        break
                matcher.rollback(num_accepted_steps)
            except Exception:
                # 此处在 CP rank 0 采样主路径，raise 会连坐所有请求 + NCCL barrier 超时；
                # Keep matcher failures local to the affected request.
                logger.exception(
                    "[SO] matcher failed during update_so_status, killing request %s (so_status=%d)",
                    seq_metadata.request_id,
                    so_status[idx],
                )
                matcher.set_aborted("SO matcher runtime failure in update_so_status")
                so_status[idx] = -1

        for idx, seq_metadata in active:
            if is_prompt:
                # Prefill has one sampling row per request.
                update_so_status(idx, seq_metadata, idx, 1)
            else:
                update_so_status(idx, seq_metadata, row_starts[idx], seq_metadata.seqlen_q)
        return so_status

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ fdcb39c83084b3dc9097ab20b7f711e1dbef76bb

@@ -0,0 +1,167 @@

+"""Structured-output mask buffers, request preparation, and host-read synchronization."""
+
+from __future__ import annotations
+
+import torch
+import torch.nn as nn
+
+from deepinfer import envs
+from deepinfer._C.engine import prepare_so_rows  # pyright: ignore[reportMissingModuleSource]
+from deepinfer.logger import init_logger
+from deepinfer.model_executor.sampling_inputs import SamplerInputs
+from deepinfer.sequence import SequenceMetadata
+from deepinfer.timer import cpu_timer
+
+logger = init_logger(__name__)
+
+
+class SoMaskBuffer(nn.Module):
+    """Own reusable CPU masks; apply kernels read the bitmask directly.
+
+    Registered buffers share the model lifetime. SO bitmasks are separate
+    from the fixed blacklist token IDs, which are applied with index_fill_.
+    Rows are indexed by gathered sampling token. Inactive rows may retain stale
+    bitmasks and must not be read by kernels.
+    """
+
+    bitmask: torch.Tensor | None  # [capacity, ceil(vocab_size / 32)], int32, pinned CPU
+    row_mask: torch.Tensor | None  # [capacity], bool, pinned CPU
+
+    def __init__(self, vocab_size: int, max_num_seqs: int, nextn: int) -> None:
+        super().__init__()
+        self.vocab_size = vocab_size
+        # Prefill uses one row per request; decode uses at most nextn + 1.
+        self.capacity = max_num_seqs * (nextn + 1)
+        self.register_buffer("bitmask", None, persistent=False)
+        self.register_buffer("row_mask", None, persistent=False)
+        self.read_done: torch.cuda.Event | None = None
+        self.pending_read: torch.cuda.Event | None = None
+        self.register_buffer("blacklist", None, persistent=False)
+        if blacklist := envs.DEEPINFER_DECODE_TOKEN_BLACKLIST:
+            from deepinfer.model_executor.utils import parse_values
+
+            values = parse_values(blacklist, 0, self.vocab_size - 1, env_key="DEEPINFER_DECODE_TOKEN_BLACKLIST")
+            self.blacklist = torch.tensor(values, dtype=torch.long).cuda()
+
+    def allocate(self) -> None:
+        """Allocate pinned source buffers and host-read completion event once."""
+        if self.bitmask is not None:
+            return
+        self.bitmask = torch.full((self.capacity, (self.vocab_size + 31) // 32), -1, dtype=torch.int32, device="cpu", pin_memory=True)
+        self.row_mask = torch.zeros(self.capacity, dtype=torch.bool, device="cpu", pin_memory=True)
+        self.read_done = torch.cuda.Event()
+
+    def reset(self) -> None:
+        """Reset row controls, including padding; inactive bitmasks need no fill."""
+        assert self.row_mask is not None
+        self.row_mask.zero_()
+
+    def record_read(self) -> None:
+        """Record eager completion after apply; graph replay records its own event."""
+        assert self.read_done is not None
+        self.read_done.record(torch.cuda.current_stream())
+        self.pending_read = self.read_done
+
+    def wait_for_read(self) -> None:
+        """Wait for the last device reader before CPU matchers overwrite masks."""
+        if self.pending_read is not None:
+            # Normally already completed by worker's previous sample_end event.
+            if not self.pending_read.query():
+                self.pending_read.synchronize()
+            self.pending_read = None
+
+    @cpu_timer.record("prepare_so_masks")  # _get_so_mask
+    def prepare_so_masks(
+        self,
+        sampler_inputs: SamplerInputs,
+        seq_metadata_list: list[SequenceMetadata] | None,
+        *,
+        is_prompt: bool,
+    ) -> list[int] | None:
+        """Advance matchers, fill pinned masks, and return native-layout SO status.
+
+        Reset all row controls, including padding. Inactive bitmasks need no fill.
+        No GPU tensor values are read back.
+        """
+        self.wait_for_read()
+        self.reset()
+        total_q = sampler_inputs.selected_token_indices.numel()
+        assert 0 <= total_q <= self.capacity
+        if seq_metadata_list is None:
+            return None
+        so_rows = prepare_so_rows(seq_metadata_list)
+        if so_rows is None:
+            return None
+        assert self.bitmask is not None and self.row_mask is not None
+        bitmask = self.bitmask[:total_q]
+        row_mask = self.row_mask[:total_q]
+        active, so_status = so_rows
+        row_starts = []
+        if not is_prompt:
+            offset = 0
+            for seq_metadata in seq_metadata_list:
+                row_starts.append(offset)
+                offset += seq_metadata.seqlen_q
+            assert offset == total_q
+
+        def update_so_status(idx: int, seq_metadata: SequenceMetadata, row_base: int, length: int) -> None:
+            if seq_metadata.last_output_token == -1:  # ignore chunked prefill
+                return
+            matcher = seq_metadata.so_matcher
+            if matcher is None:
+                logger.warning("[SO] seq_metadata.so_matcher is None, killing request %s", seq_metadata.request_id)
+                so_status[idx] = -1
+                return
+
+            if matcher.is_aborted():
+                # Compilation timeout or runtime error
+                so_status[idx] = -1
+                return
+            try:
+                if so_status[idx] == 2:
+                    for token in seq_metadata.last_accepted_token + [seq_metadata.last_output_token]:
+                        if not matcher.accept_token(token):
+                            if token == matcher.eos_token_id:
+                                matcher.set_aborted("SO matcher rejected EOS")
+                                so_status[idx] = -1
+                                return
+                            raise RuntimeError(f"matcher rejected step token {token}, upstream invariant broken")
+                elif so_status[idx] == 1:
+                    so_status[idx] = 2
+                else:
+                    raise RuntimeError(f"unexpected so_status {so_status[idx]}")
+
+                if matcher.constrained():
+                    mask_filled = matcher.fill_vocab_mask(bitmask, row_base)
+                    assert mask_filled, "填充 so mask 失败"
+                    row_mask[row_base] = True
+
+                num_accepted_steps = 0
+                for k, draft_token in enumerate(seq_metadata.last_next_n_token):
+                    if matcher.accept_token(draft_token):
+                        if k + 1 < length and matcher.constrained():
+                            mask_filled = matcher.fill_vocab_mask(bitmask, row_base + k + 1)
+                            assert mask_filled, f"填充第 {k + 1} 步 draft so mask 失败"
+                            row_mask[row_base + k + 1] = True
+                        num_accepted_steps += 1
+                    else:
+                        break
+                matcher.rollback(num_accepted_steps)
+            except Exception:
+                # 此处在 CP rank 0 采样主路径，raise 会连坐所有请求 + NCCL barrier 超时；
+                # Keep matcher failures local to the affected request.
+                logger.exception(
+                    "[SO] matcher failed during update_so_status, killing request %s (so_status=%d)",
+                    seq_metadata.request_id,
+                    so_status[idx],
+                )
+                matcher.set_aborted("SO matcher runtime failure in update_so_status")
+                so_status[idx] = -1
+
+        for idx, seq_metadata in active:
+            if is_prompt:
+                # Prefill has one sampling row per request.
+                update_so_status(idx, seq_metadata, idx, 1)
+            else:
+                update_so_status(idx, seq_metadata, row_starts[idx], seq_metadata.seqlen_q)
+        return so_status
```

</details>
