# pyg-team/pytorch_geometric · test/nn/conv/test_gat_conv.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [pyg-team/pytorch_geometric](https://github.com/pyg-team/pytorch_geometric) |
| 来源文件 | [test/nn/conv/test_gat_conv.py](https://github.com/pyg-team/pytorch_geometric/blob/45d0d08c62e787291af7cb2e107930795e44481f/test/nn/conv/test_gat_conv.py) |
| 来源版本 | `45d0d08c62e787291af7cb2e107930795e44481f` |
| 来源目录 Tree | `b9088bad0afa31536bae4bf699dd466ab47a2f63` |
| 来源内容 Blob | `327557604094e3a8503208afa44ac8a14ae40c24` |
| 摄取时间 | `2026-12-28T08:56:14.265315+00:00` |
| 归属层 | `graph-neural-networks` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/pyg_team_pytorch_geometric/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@1f622cff1ea1df457a7a99aff1e2b875e112604d` |
| 记忆实体 | `external_doc_pyg_team_pytorch_geometric_test_nn_conv_test_gat_conv_py` |

## 本次变化

- 新增行数 `155`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

from typing import Tuple

import pytest
import torch
from torch import Tensor

import torch_geometric.typing
from torch_geometric.nn import GATConv
from torch_geometric.testing import is_full_test, withDevice
from torch_geometric.typing import SparseTensor
from torch_geometric.utils import to_torch_csc_tensor


@pytest.mark.parametrize('residual', [False, True])
def test_gat_conv(residual):
    x1 = torch.randn(4, 8)
    x2 = torch.randn(2, 16)
    edge_index = torch.tensor([[0, 1, 2, 3], [0, 0, 1, 1]])
    adj1 = to_torch_csc_tensor(edge_index, size=(4, 4))

    conv = GATConv(8, 32, heads=2, residual=residual)
    assert str(conv) == 'GATConv(8, 32, heads=2)'
    out = conv(x1, edge_index)
    assert out.size() == (4, 64)
    assert torch.allclose(conv(x1, edge_index, size=(4, 4)), out)
    assert torch.allclose(conv(x1, adj1.t()), out, atol=1e-6)

    if torch_geometric.typing.WITH_TORCH_SPARSE:
        adj2 = SparseTensor.from_edge_index(edge_index, sparse_sizes=(4, 4))
        assert torch.allclose(conv(x1, adj2.t()), out, atol=1e-6)

    # Test `return_attention_weights`.
    result = conv(x1, edge_index, return_attention_weights=True)
    assert torch.allclose(result[0], out)
    assert result[1][0].size() == (2, 7)
    assert result[1][1].size() == (7, 2)
    assert result[1][1].min() >= 0 and result[1][1].max() <= 1

    result = conv(x1, adj1.t(), return_attention_weights=True)
    assert torch.allclose(result[0], out, atol=1e-6)
    assert result[1][0].size() == torch.Size([4, 4, 2])
    assert result[1][0]._nnz() == 7

    if torch_geometric.typing.WITH_TORCH_SPARSE:
        result = conv(x1, adj2.t(), return_attention_weights=True)
        assert torch.allclose(result[0], out, atol=1e-6)
        assert result[1].sizes() == [4, 4, 2] and result[1].nnz() == 7

    if is_full_test():

        class MyModule(torch.nn.Module):
            def __init__(self):
                super().__init__()
                self.conv = conv

            def forward(
                self,
                x: Tensor,
                edge_index: Tensor,
            ) -> Tuple[Tensor, Tuple[Tensor, Tensor]]:
                return self.conv(x, edge_index, return_attention_weights=True)

        jit = MyModule()
        result = jit(x1, edge_index)
        assert torch.allclose(result[0], out)
        assert result[1][0].size() == (2, 7)
        assert result[1][1].size() == (7, 2)
        assert result[1][1].min() >= 0 and result[1][1].max() <= 1

        if torch_geometric.typing.WITH_TORCH_SPARSE:

            class MyModule(torch.nn.Module):
                def __init__(self):
                    super().__init__()
                    self.conv = conv

                def forward(
                    self,
                    x: Tensor,
                    edge_index: SparseTensor,
                ) -> Tuple[Tensor, SparseTensor]:
                    return self.conv(x, edge_index,
                                     return_attention_weights=True)

            jit = MyModule()
            result = jit(x1, adj2.t())
            assert torch.allclose(result[0], out, atol=1e-6)
            assert result[1].sizes() == [4, 4, 2] and result[1].nnz() == 7

    # Test bipartite message passing:
    adj1 = to_torch_csc_tensor(edge_index, size=(4, 2))

    conv = GATConv((8, 16), 32, heads=2, residual=residual)
    assert str(conv) == 'GATConv((8, 16), 32, heads=2)'

    out1 = conv((x1, x2), edge_index)
    assert out1.size() == (2, 64)
    assert torch.allclose(conv((x1, x2), edge_index, size=(4, 2)), out1)
    assert torch.allclose(conv((x1, x2), adj1.t()), out1, atol=1e-6)

    out2 = conv((x1, None), edge_index, size=(4, 2))
    assert out2.size() == (2, 64)
    assert torch.allclose(conv((x1, None), adj1.t()), out2, atol=1e-6)

    if torch_geometric.typing.WITH_TORCH_SPARSE:
        adj2 = SparseTensor.from_edge_index(edge_index, sparse_sizes=(4, 2))
        assert torch.allclose(conv((x1, x2), adj2.t()), out1, atol=1e-6)
        assert torch.allclose(conv((x1, None), adj2.t()), out2, atol=1e-6)


def test_gat_conv_with_edge_attr():
    x = torch.randn(4, 8)
    edge_index = torch.tensor([[0, 1, 2, 3], [1, 0, 1, 1]])
    edge_weight = torch.randn(edge_index.size(1))
    edge_attr = torch.randn(edge_index.size(1), 4)

    conv = GATConv(8, 32, heads=2, edge_dim=1, fill_value=0.5)
    out = conv(x, edge_index, edge_weight)
    assert out.size() == (4, 64)
    if torch_geometric.typing.WITH_TORCH_SPARSE:
        adj1 = SparseTensor.from_edge_index(edge_index, edge_weight, (4, 4))
        with pytest.raises(NotImplementedError):
            assert torch.allclose(conv(x, adj1.t()), out)

    conv = GATConv(8, 32, heads=2, edge_dim=1, fill_value='mean')
    out = conv(x, edge_index, edge_weight)
    assert out.size() == (4, 64)
    if torch_geometric.typing.WITH_TORCH_SPARSE:
        with pytest.raises(NotImplementedError):
            assert torch.allclose(conv(x, adj1.t()), out)

    conv = GATConv(8, 32, heads=2, edge_dim=4, fill_value=0.5)
    out = conv(x, edge_index, edge_attr)
    assert out.size() == (4, 64)
    if torch_geometric.typing.WITH_TORCH_SPARSE:
        adj2 = SparseTensor.from_edge_index(edge_index, edge_attr, (4, 4))
        with pytest.raises(NotImplementedError):
            assert torch.allclose(conv(x, adj2.t()), out)

    conv = GATConv(8, 32, heads=2, edge_dim=4, fill_value='mean')
    out = conv(x, edge_index, edge_attr)
    assert out.size() == (4, 64)
    if torch_geometric.typing.WITH_TORCH_SPARSE:
        with pytest.raises(NotImplementedError):
            assert torch.allclose(conv(x, adj2.t()), out)


@withDevice
def test_gat_conv_empty_edge_index(device):
    x = torch.randn(0, 8, device=device)
    edge_index = torch.empty(2, 0, dtype=torch.long, device=device)

    conv = GATConv(8, 32, heads=2).to(device)
    out = conv(x, edge_index)
    assert out.size() == (0, 64)

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 327557604094e3a8503208afa44ac8a14ae40c24

@@ -0,0 +1,155 @@

+from typing import Tuple
+
+import pytest
+import torch
+from torch import Tensor
+
+import torch_geometric.typing
+from torch_geometric.nn import GATConv
+from torch_geometric.testing import is_full_test, withDevice
+from torch_geometric.typing import SparseTensor
+from torch_geometric.utils import to_torch_csc_tensor
+
+
+@pytest.mark.parametrize('residual', [False, True])
+def test_gat_conv(residual):
+    x1 = torch.randn(4, 8)
+    x2 = torch.randn(2, 16)
+    edge_index = torch.tensor([[0, 1, 2, 3], [0, 0, 1, 1]])
+    adj1 = to_torch_csc_tensor(edge_index, size=(4, 4))
+
+    conv = GATConv(8, 32, heads=2, residual=residual)
+    assert str(conv) == 'GATConv(8, 32, heads=2)'
+    out = conv(x1, edge_index)
+    assert out.size() == (4, 64)
+    assert torch.allclose(conv(x1, edge_index, size=(4, 4)), out)
+    assert torch.allclose(conv(x1, adj1.t()), out, atol=1e-6)
+
+    if torch_geometric.typing.WITH_TORCH_SPARSE:
+        adj2 = SparseTensor.from_edge_index(edge_index, sparse_sizes=(4, 4))
+        assert torch.allclose(conv(x1, adj2.t()), out, atol=1e-6)
+
+    # Test `return_attention_weights`.
+    result = conv(x1, edge_index, return_attention_weights=True)
+    assert torch.allclose(result[0], out)
+    assert result[1][0].size() == (2, 7)
+    assert result[1][1].size() == (7, 2)
+    assert result[1][1].min() >= 0 and result[1][1].max() <= 1
+
+    result = conv(x1, adj1.t(), return_attention_weights=True)
+    assert torch.allclose(result[0], out, atol=1e-6)
+    assert result[1][0].size() == torch.Size([4, 4, 2])
+    assert result[1][0]._nnz() == 7
+
+    if torch_geometric.typing.WITH_TORCH_SPARSE:
+        result = conv(x1, adj2.t(), return_attention_weights=True)
+        assert torch.allclose(result[0], out, atol=1e-6)
+        assert result[1].sizes() == [4, 4, 2] and result[1].nnz() == 7
+
+    if is_full_test():
+
+        class MyModule(torch.nn.Module):
+            def __init__(self):
+                super().__init__()
+                self.conv = conv
+
+            def forward(
+                self,
+                x: Tensor,
+                edge_index: Tensor,
+            ) -> Tuple[Tensor, Tuple[Tensor, Tensor]]:
+                return self.conv(x, edge_index, return_attention_weights=True)
+
+        jit = MyModule()
+        result = jit(x1, edge_index)
+        assert torch.allclose(result[0], out)
+        assert result[1][0].size() == (2, 7)
+        assert result[1][1].size() == (7, 2)
+        assert result[1][1].min() >= 0 and result[1][1].max() <= 1
+
+        if torch_geometric.typing.WITH_TORCH_SPARSE:
+
+            class MyModule(torch.nn.Module):
+                def __init__(self):
+                    super().__init__()
+                    self.conv = conv
+
+                def forward(
+                    self,
+                    x: Tensor,
+                    edge_index: SparseTensor,
+                ) -> Tuple[Tensor, SparseTensor]:
+                    return self.conv(x, edge_index,
+                                     return_attention_weights=True)
+
+            jit = MyModule()
+            result = jit(x1, adj2.t())
+            assert torch.allclose(result[0], out, atol=1e-6)
+            assert result[1].sizes() == [4, 4, 2] and result[1].nnz() == 7
+
+    # Test bipartite message passing:
+    adj1 = to_torch_csc_tensor(edge_index, size=(4, 2))
+
+    conv = GATConv((8, 16), 32, heads=2, residual=residual)
+    assert str(conv) == 'GATConv((8, 16), 32, heads=2)'
+
+    out1 = conv((x1, x2), edge_index)
+    assert out1.size() == (2, 64)
+    assert torch.allclose(conv((x1, x2), edge_index, size=(4, 2)), out1)
+    assert torch.allclose(conv((x1, x2), adj1.t()), out1, atol=1e-6)
+
+    out2 = conv((x1, None), edge_index, size=(4, 2))
+    assert out2.size() == (2, 64)
+    assert torch.allclose(conv((x1, None), adj1.t()), out2, atol=1e-6)
+
+    if torch_geometric.typing.WITH_TORCH_SPARSE:
+        adj2 = SparseTensor.from_edge_index(edge_index, sparse_sizes=(4, 2))
+        assert torch.allclose(conv((x1, x2), adj2.t()), out1, atol=1e-6)
+        assert torch.allclose(conv((x1, None), adj2.t()), out2, atol=1e-6)
+
+
+def test_gat_conv_with_edge_attr():
+    x = torch.randn(4, 8)
+    edge_index = torch.tensor([[0, 1, 2, 3], [1, 0, 1, 1]])
+    edge_weight = torch.randn(edge_index.size(1))
+    edge_attr = torch.randn(edge_index.size(1), 4)
+
+    conv = GATConv(8, 32, heads=2, edge_dim=1, fill_value=0.5)
+    out = conv(x, edge_index, edge_weight)
+    assert out.size() == (4, 64)
+    if torch_geometric.typing.WITH_TORCH_SPARSE:
+        adj1 = SparseTensor.from_edge_index(edge_index, edge_weight, (4, 4))
+        with pytest.raises(NotImplementedError):
+            assert torch.allclose(conv(x, adj1.t()), out)
+
+    conv = GATConv(8, 32, heads=2, edge_dim=1, fill_value='mean')
+    out = conv(x, edge_index, edge_weight)
+    assert out.size() == (4, 64)
+    if torch_geometric.typing.WITH_TORCH_SPARSE:
+        with pytest.raises(NotImplementedError):
+            assert torch.allclose(conv(x, adj1.t()), out)
+
+    conv = GATConv(8, 32, heads=2, edge_dim=4, fill_value=0.5)
+    out = conv(x, edge_index, edge_attr)
+    assert out.size() == (4, 64)
+    if torch_geometric.typing.WITH_TORCH_SPARSE:
+        adj2 = SparseTensor.from_edge_index(edge_index, edge_attr, (4, 4))
+        with pytest.raises(NotImplementedError):
+            assert torch.allclose(conv(x, adj2.t()), out)
+
+    conv = GATConv(8, 32, heads=2, edge_dim=4, fill_value='mean')
+    out = conv(x, edge_index, edge_attr)
+    assert out.size() == (4, 64)
+    if torch_geometric.typing.WITH_TORCH_SPARSE:
+        with pytest.raises(NotImplementedError):
+            assert torch.allclose(conv(x, adj2.t()), out)
+
+
+@withDevice
+def test_gat_conv_empty_edge_index(device):
+    x = torch.randn(0, 8, device=device)
+    edge_index = torch.empty(2, 0, dtype=torch.long, device=device)
+
+    conv = GATConv(8, 32, heads=2).to(device)
+    out = conv(x, edge_index)
+    assert out.size() == (0, 64)
```

</details>
