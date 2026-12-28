# huggingface/pytorch-image-models · timm/models/resnet.py

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [huggingface/pytorch-image-models](https://github.com/huggingface/pytorch-image-models) |
| 来源文件 | [timm/models/resnet.py](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/models/resnet.py) |
| 来源版本 | `3832dfe21084ead36484f368c172be48c8987038` |
| 来源目录 Tree | `e556787f8ef4e0a5841562b4c2506d9624a7943f` |
| 来源内容 Blob | `bc679baf48751cb330444563fc26020b066e8e70` |
| 摄取时间 | `2026-12-28T08:56:11.303994+00:00` |
| 归属层 | `vision-architectures` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/huggingface_pytorch_image_models/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@4336819097f8777b9ca64ebe49bc0bc77ae3c5f5` |
| 记忆实体 | `external_doc_huggingface_pytorch_image_models_timm_models_resnet_py` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `662284a697bc3e697bafea76cdfcb370547b9f3ce6aa461bac0925eebc8c6c87` |
| 原文字节数 | `106603` |
| 原文行数 | `2303` |

## 本次变化

- 新增行数 `2303`.
- 删除行数 `0`.
- 完整 Diff 字节数 `108985`.
- 来源变化不等于本仓执行验证或独立研究次数.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- 未发现 Markdown 标题.

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/huggingface/pytorch-image-models/blob/3832dfe21084ead36484f368c172be48c8987038/timm/models/resnet.py).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ bc679baf48751cb330444563fc26020b066e8e70

@@ -0,0 +1,2303 @@

+"""PyTorch ResNet
+
+This started as a copy of https://github.com/pytorch/vision 'resnet.py' (BSD-3-Clause) with
+additional dropout and dynamic global avg/max pool.
+
+ResNeXt, SE-ResNeXt, SENet, and MXNet Gluon stem/downsample variants, tiered stems added by Ross Wightman
+
+Papers:
+* `Deep Residual Learning for Image Recognition` - https://arxiv.org/abs/1512.03385
+* `Bag of Tricks for Image Classification with Convolutional Neural Networks` - https://arxiv.org/abs/1812.01187
+* `Aggregated Residual Transformations for Deep Neural Networks` - https://arxiv.org/abs/1611.05431
+* `Wide Residual Networks` - https://arxiv.org/abs/1605.07146
+* `Squeeze-and-Excitation Networks` - https://arxiv.org/abs/1709.01507
+* `ECA-Net: Efficient Channel Attention for Deep Convolutional Neural Networks` - https://arxiv.org/abs/1910.03151
+* `Making Convolutional Networks Shift-Invariant Again` - https://arxiv.org/abs/1904.11486
+* `Group Normalization` - https://arxiv.org/abs/1803.08494
+* `Revisiting ResNets: Improved Training and Scaling Strategies` - https://arxiv.org/abs/2103.07579
+* `ResNet strikes back: An improved training procedure in timm` - https://arxiv.org/abs/2110.00476
+* `Billion-scale semi-supervised learning for image classification` - https://arxiv.org/abs/1905.00546
+* `Exploring the Limits of Weakly Supervised Pretraining` - https://arxiv.org/abs/1805.00932
+* `Knapsack Pruning with Inner Distillation` - https://arxiv.org/abs/2002.08258
+
+Copyright 2019, Ross Wightman
+"""
+import math
+from functools import partial
+from typing import Any, Dict, List, Optional, Tuple, Type, Union
+
+import torch
+import torch.nn as nn
+import torch.nn.functional as F
+
+from timm.data import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD
+from timm.layers import DropBlock2d, DropPath, AvgPool2dSame, BlurPool2d, LayerType, create_attn, \
+    get_attn, get_act_layer, get_norm_layer, create_classifier, create_aa, to_ntuple, get_device_dtype
+from ._builder import build_model_with_cfg
+from ._features import feature_take_indices
+from ._manipulate import checkpoint_seq
+from ._registry import register_model, generate_default_cfgs, register_model_deprecations
+
+__all__ = ['ResNet', 'BasicBlock', 'Bottleneck']  # model_registry will add each entrypoint fn to this
+
+
+def get_padding(kernel_size: int, stride: int, dilation: int = 1) -> int:
+    padding = ((stride - 1) + dilation * (kernel_size - 1)) // 2
+    return padding
+
+
+class BasicBlock(nn.Module):
+    """Basic residual block for ResNet.
+
+    This is the standard residual block used in ResNet-18 and ResNet-34.
+    """
+    expansion = 1
+
+    def __init__(
+            self,
+            inplanes: int,
+            planes: int,
+            stride: int = 1,
+            downsample: Optional[nn.Module] = None,
+            cardinality: int = 1,
+            base_width: int = 64,
+            reduce_first: int = 1,
+            dilation: int = 1,
+            first_dilation: Optional[int] = None,
+            act_layer: Type[nn.Module] = nn.ReLU,
+            norm_layer: Type[nn.Module] = nn.BatchNorm2d,
+            attn_layer: Optional[Type[nn.Module]] = None,
+            aa_layer: Optional[Type[nn.Module]] = None,
+            drop_block: Optional[Type[nn.Module]] = None,
+            drop_path: Optional[nn.Module] = None,
+            device=None,
+            dtype=None,
+    ) -> None:
+        """
+        Args:
+            inplanes: Input channel dimensionality.
+            planes: Used to determine output channel dimensionalities.
+            stride: Stride used in convolution layers.
+            downsample: Optional downsample layer for residual path.
+            cardinality: Number of convolution groups.
+            base_width: Base width used to determine output channel dimensionality.
+            reduce_first: Reduction factor for first convolution output width of residual blocks.
+            dilation: Dilation rate for convolution layers.
+            first_dilation: Dilation rate for first convolution layer.
+            act_layer: Activation layer class.
+            norm_layer: Normalization layer class.
+            attn_layer: Attention layer class.
+            aa_layer: Anti-aliasing layer class.
+            drop_block: DropBlock layer class.
+            drop_path: Optional DropPath layer instance.
+        """
+        dd = {'device': device, 'dtype': dtype}
+        super().__init__()
+
+        assert cardinality == 1, 'BasicBlock only supports cardinality of 1'
+        assert base_width == 64, 'BasicBlock does not support changing base width'
+        first_planes = planes // reduce_first
+        outplanes = planes * self.expansion
+        first_dilation = first_dilation or dilation
+        use_aa = aa_layer is not None and (stride == 2 or first_dilation != dilation)
+
+        self.conv1 = nn.Conv2d(
+            inplanes,
+            first_planes,
+            kernel_size=3,
+            stride=1 if use_aa else stride,
+            padding=first_dilation,
+            dilation=first_dilation,
+            bias=False,
+            **dd,
+        )
+        self.bn1 = norm_layer(first_planes, **dd)
+        self.drop_block = drop_block() if drop_block is not None else nn.Identity()
+        self.act1 = act_layer(inplace=True)
+        self.aa = create_aa(aa_layer, channels=first_planes, stride=stride, enable=use_aa, **dd)
+
+        self.conv2 = nn.Conv2d(
+            first_planes,
+            outplanes,
+            kernel_size=3,
+            padding=dilation,
+            dilation=dilation,
+            bias=False,
+            **dd,
+        )
+        self.bn2 = norm_layer(outplanes, **dd)
+
+        self.se = create_attn(attn_layer, outplanes, **dd)
+
+        self.act2 = act_layer(inplace=True)
+        self.downsample = downsample
+        self.stride = stride
+        self.dilation = dilation
+        self.drop_path = drop_path
+
+    def zero_init_last(self) -> None:
+        """Initialize the last batch norm layer weights to zero for better convergence."""
+        if getattr(self.bn2, 'weight', None) is not None:
+            nn.init.zeros_(self.bn2.weight)
+
+    def forward(self, x: torch.Tensor) -> torch.Tensor:
+        shortcut = x
+
+        x = self.conv1(x)
+        x = self.bn1(x)
+        x = self.drop_block(x)
+        x = self.act1(x)
+        x = self.aa(x)
+
+        x = self.conv2(x)
+        x = self.bn2(x)
+
+        if self.se is not None:
+            x = self.se(x)
+
+        if self.drop_path is not None:
+            x = self.drop_path(x)
+
+        if self.downsample is not None:
+            shortcut = self.downsample(shortcut)
+        x += shortcut
+        x = self.act2(x)
+
+        return x
+
+
+class Bottleneck(nn.Module):
+    """Bottleneck residual block for ResNet.
+
+    This is the bottleneck block used in ResNet-50, ResNet-101, and ResNet-152.
+    """
+    expansion = 4
+
+    def __init__(
+            self,
+            inplanes: int,
+            planes: int,
+            stride: int = 1,
+            downsample: Optional[nn.Module] = None,
+            cardinality: int = 1,
+            base_width: int = 64,
+            reduce_first: int = 1,
+            dilation: int = 1,
+            first_dilation: Optional[int] = None,
+            act_layer: Type[nn.Module] = nn.ReLU,
+            norm_layer: Type[nn.Module] = nn.BatchNorm2d,
+            attn_layer: Optional[Type[nn.Module]] = None,
+            aa_layer: Optional[Type[nn.Module]] = None,
+            drop_block: Optional[Type[nn.Module]] = None,
+            drop_path: Optional[nn.Module] = None,
+            device=None,
+            dtype=None,
+    ) -> None:
+        """
+        Args:
+            inplanes: Input channel dimensionality.
+            planes: Used to determine output channel dimensionalities.
+            stride: Stride used in convolution layers.
+            downsample: Optional downsample layer for residual path.
+            cardinality: Number of convolution groups.
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
