# huggingface/pytorch-image-models · timm/models/vision_transformer.py

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [huggingface/pytorch-image-models](https://github.com/huggingface/pytorch-image-models) |
| 来源文件 | [timm/models/vision_transformer.py](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/models/vision_transformer.py) |
| 来源版本 | `3832dfe21084ead36484f368c172be48c8987038` |
| 来源目录 Tree | `e556787f8ef4e0a5841562b4c2506d9624a7943f` |
| 来源内容 Blob | `7efa46524fe69b5b95182266bd4be7a388c97bbe` |
| 摄取时间 | `2026-12-28T08:56:11.923436+00:00` |
| 归属层 | `vision-architectures` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/huggingface_pytorch_image_models/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@4336819097f8777b9ca64ebe49bc0bc77ae3c5f5` |
| 记忆实体 | `external_doc_huggingface_pytorch_image_models_timm_models_vision_transformer_py` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `b9fc5129fbff9fbb81c50a1a35e0a786807c6d4310d4fd9d1e8d8f7c58ca87d7` |
| 原文字节数 | `234580` |
| 原文行数 | `5296` |

## 本次变化

- 新增行数 `5296`.
- 删除行数 `0`.
- 完整 Diff 字节数 `239955`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Global flag to use NaFlexVit instead of VisionTransformer
- RADIO pos embed resize align_corners matches each checkpoint's HF Hub code. All C-RADIOv3 were released w/
- align_corners=True, the v3-L/g repo code switched to False in 2025-07 (weights unchanged), C-RADIOv4 uses False.
- Experimental models below

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/models/vision_transformer.py).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 7efa46524fe69b5b95182266bd4be7a388c97bbe

@@ -0,0 +1,5296 @@

+""" Vision Transformer (ViT) in PyTorch
+
+A PyTorch implement of Vision Transformers as described in:
+
+  * `An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale` - https://arxiv.org/abs/2010.11929
+  * `How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers` - https://arxiv.org/abs/2106.10270
+  * `FlexiViT: One Model for All Patch Sizes` - https://arxiv.org/abs/2212.08013
+
+Papers for additional architecture variants and pretrained weights supported here:
+
+  * Architecture variants
+    * `Scaling Vision Transformers` - https://arxiv.org/abs/2106.04560
+    * `Three things everyone should know about Vision Transformers` - https://arxiv.org/abs/2203.09795
+    * `Scaling Vision Transformers to 22 Billion Parameters` - https://arxiv.org/abs/2302.05442
+    * `Getting ViT in Shape: Scaling Laws for Compute-Optimal Model Design` - https://arxiv.org/abs/2305.13035
+    * `Vision Transformers Need Registers` - https://arxiv.org/abs/2309.16588
+    * `Differential Transformer` - https://arxiv.org/abs/2410.05258
+  * Supervised pretrained weights
+    * `When Vision Transformers Outperform ResNets without Pre-training or Strong Data Augmentations` - https://arxiv.org/abs/2106.01548
+    * `ImageNet-21K Pretraining for the Masses` - https://arxiv.org/abs/2104.10972
+  * Self-supervised pretrained weights
+    * `Emerging Properties in Self-Supervised Vision Transformers` - https://arxiv.org/abs/2104.14294
+    * `DINOv2: Learning Robust Visual Features without Supervision` - https://arxiv.org/abs/2304.07193
+    * `Masked Autoencoders Are Scalable Vision Learners` - https://arxiv.org/abs/2111.06377
+    * `Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture` - https://arxiv.org/abs/2301.08243
+    * `EVA: Exploring the Limits of Masked Visual Representation Learning at Scale` - https://arxiv.org/abs/2211.07636
+    * `Image as a Foreign Language: BEiT Pretraining for All Vision and Vision-Language Tasks` - https://arxiv.org/abs/2208.10442
+    * `Multimodal Autoregressive Pre-training of Large Vision Encoders` - https://arxiv.org/abs/2411.14402
+  * Image-text pretrained weights (CLIP, SigLIP, etc)
+    * `Learning Transferable Visual Models From Natural Language Supervision` - https://arxiv.org/abs/2103.00020
+    * `Reproducible scaling laws for contrastive language-image learning` - https://arxiv.org/abs/2212.07143
+    * `DataComp: In search of the next generation of multimodal datasets` - https://arxiv.org/abs/2304.14108
+    * `Data Filtering Networks` - https://arxiv.org/abs/2309.17425
+    * `Demystifying CLIP Data` - https://arxiv.org/abs/2309.16671
+    * `Altogether: Image Captioning via Re-aligning Alt-text` - https://arxiv.org/abs/2410.17251
+    * `Meta CLIP 2: A Worldwide Scaling Recipe` - https://arxiv.org/abs/2507.22062
+    * `TinyCLIP: CLIP Distillation via Affinity Mimicking and Weight Inheritance` - https://arxiv.org/abs/2309.12314
+    * `MobileCLIP2: Improving Multi-Modal Reinforced Training` - https://arxiv.org/abs/2508.20691
+    * `Sigmoid Loss for Language Image Pre-Training` - https://arxiv.org/abs/2303.15343
+    * `SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features` - https://arxiv.org/abs/2502.14786
+    * `PaliGemma: A versatile 3B VLM for transfer` - https://arxiv.org/abs/2407.07726
+    * `PaliGemma 2: A Family of Versatile VLMs for Transfer` - https://arxiv.org/abs/2412.03555
+    * `TIPSv2: Advancing Vision-Language Pretraining with Enhanced Patch-Text Alignment` - https://arxiv.org/abs/2604.12012
+  * InternViT pretrained weights
+    * `Mini-InternVL: A Flexible-Transfer Pocket Multimodal Model with 5% Parameters and 90% Performance` - https://arxiv.org/abs/2410.16261
+    * `Expanding Performance Boundaries of Open-Source Multimodal Models with Model, Data, and Test-Time Scaling` - https://arxiv.org/abs/2412.05271
+
+The official jax code is released and available at
+  * https://github.com/google-research/vision_transformer
+  * https://github.com/google-research/big_vision
+
+Acknowledgments:
+  * The paper authors for releasing code and weights, thanks!
+  * I fixed my class token impl based on Phil Wang's https://github.com/lucidrains/vit-pytorch
+  * Simple transformer style inspired by Andrej Karpathy's https://github.com/karpathy/minGPT
+  * Bert reference code checks against Huggingface Transformers and Tensorflow Bert
+
+Hacked together by / Copyright 2020, Ross Wightman
+"""
+import copy
+import logging
+import math
+import os
+from collections import OrderedDict
+from functools import partial
+from typing import Any, Callable, Dict, Optional, Set, Tuple, Type, Union, List
+try:
+    from typing import Literal
+except ImportError:
+    from typing_extensions import Literal
+
+import torch
+import torch.nn as nn
+import torch.nn.functional as F
+from torch.jit import Final
+
+from timm.data import (
+    IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD,
+    IMAGENET_INCEPTION_MEAN, IMAGENET_INCEPTION_STD,
+    OPENAI_CLIP_MEAN, OPENAI_CLIP_STD
+)
+from timm.layers import (
+    get_device_dtype,
+    # Preserve direct imports from timm.models.vision_transformer.
+    Attention as Attention,
+    AttentionFlex as AttentionFlex,
+    DiffAttention as DiffAttention,
+    create_self_attn,
+    AttentionPoolLatent,
+    AttentionPoolPrr,
+    get_self_attn,
+    resolve_attn_backend,
+    apply_attn_backend,
+    PatchEmbed,
+    Mlp,
+    SwiGLUPacked,
+    SwiGLU,
+    LayerNorm,
+    RmsNorm,
+    DropPath,
+    calculate_drop_path_rates,
+    PatchDropout,
+    trunc_normal_,
+    lecun_normal_,
+    resample_patch_embed,
+    resample_abs_pos_embed,
+    resample_abs_pos_embed_nhwc,
+    use_fused_attn,
+    get_act_layer,
+    get_norm_layer,
+    maybe_add_mask,
+    resolve_self_attn_mask,
+    LayerType,
+    LayerScale,
+)
+from ._input import get_pretrained_grid_size, update_model_args, update_model_input_size
+from ._builder import build_model_with_cfg
+from ._features import feature_take_indices
+from ._helpers import _load_npz_checkpoint
+from ._manipulate import named_apply, checkpoint, checkpoint_seq, adapt_input_conv
+from ._registry import generate_default_cfgs, register_model, register_model_deprecations
+
+__all__ = ['VisionTransformer']  # model_registry will add each entrypoint fn to this
+
+
+_logger = logging.getLogger(__name__)
+
+
+class Block(nn.Module):
+    """Transformer block with pre-normalization."""
+
+    def __init__(
+            self,
+            dim: int,
+            num_heads: int,
+            mlp_ratio: float = 4.,
+            qkv_bias: bool = False,
+            qk_norm: bool = False,
+            scale_attn_norm: bool = False,
+            scale_mlp_norm: bool = False,
+            proj_bias: bool = True,
+            proj_drop: float = 0.,
+            attn_drop: float = 0.,
+            init_values: Optional[float] = None,
+            drop_path: float = 0.,
+            act_layer: Type[nn.Module] = nn.GELU,
+            norm_layer: Type[nn.Module] = LayerNorm,
+            mlp_layer: Type[nn.Module] = Mlp,
+            attn_layer: Optional[LayerType] = None,
+            attn_backend: Optional[str] = None,
+            depth: int = 0,
+            device=None,
+            dtype=None,
+    ) -> None:
+        """Initialize Block.
+
+        Args:
+            dim: Number of input channels.
+            num_heads: Number of attention heads.
+            mlp_ratio: Ratio of mlp hidden dim to embedding dim.
+            qkv_bias: If True, add a learnable bias to query, key, value.
+            qk_norm: If True, apply normalization to query and key.
+            proj_bias: If True, add bias to output projection.
+            proj_drop: Projection dropout rate.
+            attn_drop: Attention dropout rate.
+            init_values: Initial values for layer scale.
+            drop_path: Stochastic depth rate.
+            act_layer: Activation layer.
+            norm_layer: Normalization layer.
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
