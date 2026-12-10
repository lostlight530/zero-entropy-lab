# vllm-project/vllm · docs/design/expert_substitution.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [vllm-project/vllm](https://github.com/vllm-project/vllm) |
| 来源文件 | [docs/design/expert_substitution.md](https://github.com/vllm-project/vllm/blob/974bded893a932e06b62e25f64b61b079d642c52/docs/design/expert_substitution.md) |
| 来源版本 | `974bded893a932e06b62e25f64b61b079d642c52` |
| 来源目录 Tree | `c495da8aec9ac42beb3cf59a595aeeb82d9c6071` |
| 来源内容 Blob | `4218bbdd8bdf8d26e7c94a240a12c9b5c6de7840` |
| 摄取时间 | `2026-12-10T10:02:38.763183+00:00` |
| 归属层 | `serving-inference` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_vllm_project_vllm_docs_design_expert_substitution_md` |

## 本次变化

- 新增行数 `115`.
- 删除行数 `94`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- Expert substitution (MoNE)
- Loading a MoNE checkpoint
- Supported formats and limitations
- Checkpoint format
- Semantics and execution

<details>
<summary>展开完整外部原文</summary>

# Expert substitution (MoNE)

[Mixture of Novices and Experts (MoNE)](https://arxiv.org/abs/2507.00390)
replaces low-importance MoE experts with "novices" that return constant vectors.
vLLM stores only retained expert MLPs and novice vectors, and combines their
outputs using the model's router weights.

## Loading a MoNE checkpoint

Load a compatible llmcompressor `MoNePruningModifier` export normally, such as
[Qwen3.6-35B-A3B-MoNe-20](https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-MoNe-20):

```python
from vllm import LLM

llm = LLM(model="inference-optimization/Qwen3.6-35B-A3B-MoNe-20")
```

The same checkpoint works with `vllm serve`. Metadata enables MoNE
automatically; unpruned layers use their normal implementation.

Request TRT-LLM with `kernel_config={"moe_backend": "flashinfer_trtllm"}`
in `LLM`, or `--kernel-config '{"moe_backend": "flashinfer_trtllm"}'` when
serving. MXFP4 requires explicit selection; INT4 also requires
`VLLM_USE_FLASHINFER_MOE_INT4=1`. Automatic selection can fall back to a
compatible decomposed backend.

## Supported formats and limitations

Both decomposed and TRT-LLM monolithic execution support unquantized experts
and compressed-tensors FP8 (per-tensor or block-scaled), NVFP4, MXFP4, and
symmetric group-32 INT4. Other quantization formats are not enabled for MoNE.

MoNE's monolithic path reconstructs novice weights only for ungrouped,
renormalized softmax routing (`Renormalize` or `RenormalizeNaive`). Other routing
methods need a compatible decomposed backend.

Tensor parallelism is supported. Loading handles pipeline-stage and MTP
ownership; full distributed generation is not validated. Models must use
`FusedMoEFactory` with default `RoutedExperts`, one substituted MoE per decoder
layer, and exactly one layer index in its prefix. Paths bypassing the factory,
such as native MegaMoE, are not supported.

Expert, data, prefill context, and sequence parallelism, EPLB, MoE LoRA, fused
shared experts, router weighting on expert inputs, custom `RoutedExperts`
classes, and routed input/output transforms are rejected at initialization.
Deferred MoE finalize and layerwise weight reloads are also unsupported.

Grouped-routing exports must preserve expert groups. Globally moving retained
experts before novices can change routing when `n_group > 1` and
`topk_group < n_group`. Affected exports need correction in llm-compressor;
vLLM does not detect or repair this. Single-group routing is unaffected.

## Checkpoint format

Let `E` be the original expert count, including novices, and `R` the retained
count.

Keep the original architecture and declare retained counts in
`quantization_config.moe_sparsity_config`:

```json
{
  "architectures": ["Qwen3MoeForCausalLM"],
  "num_experts": 128,
  "quantization_config": {
    "config_groups": {},
    "format": "fakequant",
    "quant_method": "compressed-tensors",
    "quantization_status": "compressed",
    "moe_sparsity_config": {
      "method": "novice",
      "num_experts": [109, 109, null, 109]
    }
  }
}
```

Index the list by decoder layer, including dense layers. Use `null` or `E` for
unpruned layers; other counts must satisfy `1 <= R < E`. Keep the architecture's
expert count at `E`. VLM metadata may be on the text or outer model config.

In each pruned layer:

* Router rows `[0, R)` name retained experts; rows `[R, E)` name novices.
* Compact expert tensors contain only the `R` retained MLPs, in router order.
* A floating-point `mlp.experts.novices` tensor has shape `[E - R, hidden_size]`,
  with row `j - R` holding the constant for logical expert `j`.

The first layer above uses these unquantized stacked tensors:

```text
model.layers.0.mlp.gate.weight            # [128, hidden]
model.layers.0.mlp.experts.gate_up_proj   # [109, 2 * intermediate, hidden]
model.layers.0.mlp.experts.down_proj      # [109, hidden, intermediate]
model.layers.0.mlp.experts.novices        # [19, hidden]
```

Keep the model's existing layout and projection names. Per-expert exports use
IDs `0` through `R - 1`, for example `mlp.experts.0.gate_proj.weight`.
DeepSeek V3.2 NVIDIA and GLM-5-Next require this per-expert layout.

Loading fails if a local novice tensor is missing, has the wrong shape, or
contains NaNs. Direct `load_weights` calls can update individual novice tensors.

Metadata alone cannot convert a checkpoint: router rows, retained weights, and
novices must agree. Legacy `approximate_experts` / `.approx_value` and
transform-based substitution formats are not supported.

Quantized weights and per-expert scales retain their format with leading
dimension `R`; novices remain floating point. Unlike the unquantized example,
`config_groups` must describe the quantized projections, including stacked
targets such as `mlp.experts.gate_up_proj`.

## Semantics and execution

A novice contributes its constant vector times its routing weight, retaining
the model's top-k, normalization, and scaling rules. Novice weights are not
redistributed to retained experts. For example:

```text
0.25 * expert_0(x) + 0.75 * novice_3
```

Both paths store only `R` MLPs and add novice output once, on TP rank 0 before
scaling and reduction. Novice calculation uses dense weights in the vectors'
dtype even when no novices are selected, with temporary memory proportional
to `num_tokens * (E - R)`.

* **Decomposed execution** changes novice selections into zero-weight routes
  to retained expert 0. The backend still receives `top_k` slots per token,
  so those selections can schedule redundant expert GEMMs.
* **Monolithic execution** routes over all `E` experts but executes only
  `[0, R)`, capturing selected IDs through the existing `routing_sink` to
  reconstruct novice weights. Novice selections require no expert GEMMs or
  dummy MLP weights.

Ordinary checkpoints request no internal MoNE routing capture and run no
novice accumulation.

Fewer stored weights do not guarantee lower latency; measure the backend and
token counts relevant to the workload.

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 4218bbdd8bdf8d26e7c94a240a12c9b5c6de7840

@@ -1,121 +1,142 @@

 # Expert substitution (MoNE)
 
 [Mixture of Novices and Experts (MoNE)](https://arxiv.org/abs/2507.00390)
-prunes MoE layers by replacing redundant experts with "novices" that return a
-constant vector. vLLM loads the retained experts into compact weights and adds
-the novices' output separately, so pruned experts use no MLP weight memory and
-no MoE backend needs to know about them.
+replaces low-importance MoE experts with "novices" that return constant vectors.
+vLLM stores only retained expert MLPs and novice vectors, and combines their
+outputs using the model's router weights.
+
+## Loading a MoNE checkpoint
+
+Load a compatible llmcompressor `MoNePruningModifier` export normally, such as
+[Qwen3.6-35B-A3B-MoNe-20](https://huggingface.co/inference-optimization/Qwen3.6-35B-A3B-MoNe-20):
+
+```python
+from vllm import LLM
+
+llm = LLM(model="inference-optimization/Qwen3.6-35B-A3B-MoNe-20")
+```
+
+The same checkpoint works with `vllm serve`. Metadata enables MoNE
+automatically; unpruned layers use their normal implementation.
+
+Request TRT-LLM with `kernel_config={"moe_backend": "flashinfer_trtllm"}`
+in `LLM`, or `--kernel-config '{"moe_backend": "flashinfer_trtllm"}'` when
+serving. MXFP4 requires explicit selection; INT4 also requires
+`VLLM_USE_FLASHINFER_MOE_INT4=1`. Automatic selection can fall back to a
+compatible decomposed backend.
+
+## Supported formats and limitations
+
+Both decomposed and TRT-LLM monolithic execution support unquantized experts
+and compressed-tensors FP8 (per-tensor or block-scaled), NVFP4, MXFP4, and
+symmetric group-32 INT4. Other quantization formats are not enabled for MoNE.
+
+MoNE's monolithic path reconstructs novice weights only for ungrouped,
+renormalized softmax routing (`Renormalize` or `RenormalizeNaive`). Other routing
+methods need a compatible decomposed backend.
+
+Tensor parallelism is supported. Loading handles pipeline-stage and MTP
+ownership; full distributed generation is not validated. Models must use
+`FusedMoEFactory` with default `RoutedExperts`, one substituted MoE per decoder
+layer, and exactly one layer index in its prefix. Paths bypassing the factory,
+such as native MegaMoE, are not supported.
+
+Expert, data, prefill context, and sequence parallelism, EPLB, MoE LoRA, fused
+shared experts, router weighting on expert inputs, custom `RoutedExperts`
+classes, and routed input/output transforms are rejected at initialization.
+Deferred MoE finalize and layerwise weight reloads are also unsupported.
+
+Grouped-routing exports must preserve expert groups. Globally moving retained
+experts before novices can change routing when `n_group > 1` and
+`topk_group < n_group`. Affected exports need correction in llm-compressor;
+vLLM does not detect or repair this. Single-group routing is unaffected.
 
 ## Checkpoint format
 
-The checkpoint keeps the original architecture. `config.json` lists the
-substituted experts of each decoder layer:
+Let `E` be the original expert count, including novices, and `R` the retained
+count.
+
+Keep the original architecture and declare retained counts in
+`quantization_config.moe_sparsity_config`:
 
 ```json
 {
-  "architectures": ["DeepseekV2ForCausalLM"],
-  "n_routed_experts": 64,
-  "approximate_experts": {
-    "1": [1, 6, 8, 12],
-    "2": [0, 3, 17, 40]
-  }
-}
-```
-
-For VLMs, `approximate_experts` may live on the text config. Retained experts
-keep their logical checkpoint names. Each substituted expert stores one
-`[hidden_size]` tensor instead of its MLP:
-
-```text
-model.layers.1.mlp.experts.0.gate_proj.weight
-model.layers.1.mlp.experts.1.approx_value
-```
-
-Alternatively, `compression_config.transform_config.expert_substitution`
-declares the same information with explicitly named constant tensors:
-
-```json
-{
-  "compression_config": {
-    "transform_config": {
-      "expert_substitution": {
-        "version": 1,
-        "router_semantics": {
-          "preserve_logical_expert_ids": true,
-          "preserve_router_weights": true,
-          "renormalize_after_substitution": false
-        },
-        "targets": {
-          "model.layers.1.mlp.experts": {
-            "num_logical_experts": 64,
-            "weight_layout": "compact_retained_experts",
-            "replacements": {
-              "1": {
-                "format": "constant-v1",
-                "tensors": {"value": "model.layers.1.mlp.expert_replacements.1.value"}
-              }
-            }
-          }
-        }
-      }
+  "architectures": ["Qwen3MoeForCausalLM"],
+  "num_experts": 128,
+  "quantization_config": {
+    "config_groups": {},
+    "format": "fakequant",
+    "quant_method": "compressed-tensors",
+    "quantization_status": "compressed",
+    "moe_sparsity_config": {
+      "method": "novice",
+      "num_experts": [109, 109, null, 109]
     }
   }
 }
 ```
 
-Only the values shown for `version`, `router_semantics`, `weight_layout`, and
-`format` are supported. Each target path must contain exactly one layer index.
-This form is not yet accepted alongside compressed-tensors quantization, whose
-`transform_config` schema does not include `expert_substitution`.
+Index the list by decoder layer, including dense layers. Use `null` or `E` for
+unpruned layers; other counts must satisfy `1 <= R < E`. Keep the architecture's
+expert count at `E`. VLM metadata may be on the text or outer model config.
 
-## Semantics
+In each pruned layer:
 
-For a substituted expert `j` with constant `v_j` and router weight `w_j(x)`,
-the expert contributes `w_j(x) v_j`. Routing is unchanged: router weights are
-neither renormalized nor redistributed to retained experts.
+* Router rows `[0, R)` name retained experts; rows `[R, E)` name novices.
+* Compact expert tensors contain only the `R` retained MLPs, in router order.
+* A floating-point `mlp.experts.novices` tensor has shape `[E - R, hidden_size]`,
+  with row `j - R` holding the constant for logical expert `j`.
 
-## Execution
+The first layer above uses these unquantized stacked tensors:
 
-`FusedMoEFactory` matches each MoE layer to `approximate_experts` by the layer
-index in its prefix and, for a match, builds `SubstitutedRoutedExperts`, which:
+```text
+model.layers.0.mlp.gate.weight            # [128, hidden]
+model.layers.0.mlp.experts.gate_up_proj   # [109, 2 * intermediate, hidden]
+model.layers.0.mlp.experts.down_proj      # [109, hidden, intermediate]
+model.layers.0.mlp.experts.novices        # [19, hidden]
+```
 
-1. allocates weights only for retained experts, in ascending logical order;
-2. after routing, sums `w_j(x) v_j` over substituted routes in FP32;
-3. rewrites substituted routes as zero-weight routes to physical expert 0 and
-   retained routes as compact physical IDs, preserving the `[num_tokens, top_k]`
-   contract of every decomposed backend;
-4. adds the constant output on one tensor-parallel rank, before the partial
-   outputs are all-reduced.
+Keep the model's existing layout and projection names. Per-expert exports use
+IDs `0` through `R - 1`, for example `mlp.experts.0.gate_proj.weight`.
+DeepSeek V3.2 NVIDIA and GLM-5-Next require this per-expert layout.
 
-Zero-weight routes may schedule some unnecessary GEMM work; the memory savings
-are unaffected. Monolithic backends route internally and are not selected.
+Loading fails if a local novice tensor is missing, has the wrong shape, or
+contains NaNs. Direct `load_weights` calls can update individual novice tensors.
 
-## Weight loading
+Metadata alone cannot convert a checkpoint: router rows, retained weights, and
+novices must agree. Legacy `approximate_experts` / `.approx_value` and
+transform-based substitution formats are not supported.
 
-Retained experts are loaded through the standard expert mapping by logical ID
-and placed in their compact row. Substituted IDs map to no local row, the same
-way expert parallelism skips non-local experts.
+Quantized weights and per-expert scales retain their format with leading
+dimension `R`; novices remain floating point. Unlike the unquantized example,
+`config_groups` must describe the quantized projections, including stacked
+targets such as `mlp.experts.gate_up_proj`.
 
-Constant tensors are consumed at the model's `load_weights` boundary, so
-initial loading and direct weight updates share one path. `approx_value` tensors of
-layers that the model does not build (other pipeline stages, MTP layers) are
-passed through to the model's loader, which skips them like any other weight
-it does not own. Explicitly named constants are always consumed, and dropped
-when their layer is built elsewhere. Loading fails if a local substituted
-expert has no constant.
+## Semantics and execution
 
-Direct `load_weights` updates may change individual constants. Layerwise
-reloads (`reload_weights` in checkpoint format) are rejected, and the model
-keeps its previous weights.
+A novice contributes its constant vector times its routing weight, retaining
+the model's top-k, normalization, and scaling rules. Novice weights are not
+redistributed to retained experts. For example:
 
-## Supported configurations
+```text
+0.25 * expert_0(x) + 0.75 * novice_3
+```
 
-- Models whose MoE layers use `FusedMoEFactory` with the default
-  `RoutedExperts`, and whose MoE prefix contains exactly one layer index.
-- Unquantized experts.
-- Tensor and pipeline parallelism, including MTP draft models.
-- Any decomposed MoE backend.
+Both paths store only `R` MLPs and add novice output once, on TP rank 0 before
+scaling and reduction. Novice calculation uses dense weights in the vectors'
+dtype even when no novices are selected, with temporary memory proportional
+to `num_tokens * (E - R)`.
 
-Expert and data parallelism, EPLB, MoE LoRA, fused shared experts, quantized
-experts, and routed input/output transforms are rejected at initialization.
-Deferred MoE finalize and layerwise weight reloads are rejected when used.
+* **Decomposed execution** changes novice selections into zero-weight routes
+  to retained expert 0. The backend still receives `top_k` slots per token,
+  so those selections can schedule redundant expert GEMMs.
+* **Monolithic execution** routes over all `E` experts but executes only
+  `[0, R)`, capturing selected IDs through the existing `routing_sink` to
+  reconstruct novice weights. Novice selections require no expert GEMMs or
+  dummy MLP weights.
+
+Ordinary checkpoints request no internal MoNE routing capture and run no
+novice accumulation.
+
+Fewer stored weights do not guarantee lower latency; measure the backend and
+token counts relevant to the workload.
```

</details>
