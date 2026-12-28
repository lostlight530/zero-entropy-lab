# pyg-team/pytorch_geometric · test/nn/conv/test_gcn_conv.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [pyg-team/pytorch_geometric](https://github.com/pyg-team/pytorch_geometric) |
| 来源文件 | [test/nn/conv/test_gcn_conv.py](https://github.com/pyg-team/pytorch_geometric/blob/45d0d08c62e787291af7cb2e107930795e44481f/test/nn/conv/test_gcn_conv.py) |
| 来源版本 | `45d0d08c62e787291af7cb2e107930795e44481f` |
| 来源目录 Tree | `b9088bad0afa31536bae4bf699dd466ab47a2f63` |
| 来源内容 Blob | `8529ae6a21d3a05d73665dec6f713a3dbe0c1def` |
| 摄取时间 | `2026-12-28T08:56:14.568896+00:00` |
| 归属层 | `graph-neural-networks` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/pyg_team_pytorch_geometric/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@1f622cff1ea1df457a7a99aff1e2b875e112604d` |
| 记忆实体 | `external_doc_pyg_team_pytorch_geometric_test_nn_conv_test_gcn_conv_py` |

## 本次变化

- 新增行数 `119`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

import pytest
import torch

import torch_geometric.typing
from torch_geometric.nn import GCNConv
from torch_geometric.nn.conv.gcn_conv import gcn_norm
from torch_geometric.typing import WITH_PT21, SparseTensor
from torch_geometric.utils import to_torch_coo_tensor, to_torch_csc_tensor


def test_gcn_conv():
    x = torch.randn(4, 16)
    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])
    value = torch.rand(edge_index.size(1))
    adj1 = to_torch_csc_tensor(edge_index, size=(4, 4))
    adj2 = to_torch_csc_tensor(edge_index, value, size=(4, 4))

    conv = GCNConv(16, 32)
    assert str(conv) == 'GCNConv(16, 32)'

    out1 = conv(x, edge_index)
    assert out1.size() == (4, 32)
    assert torch.allclose(conv(x, adj1.t()), out1, atol=1e-6)

    out2 = conv(x, edge_index, value)
    assert out2.size() == (4, 32)
    assert torch.allclose(conv(x, adj2.t()), out2, atol=1e-6)

    if torch_geometric.typing.WITH_TORCH_SPARSE:
        adj3 = SparseTensor.from_edge_index(edge_index, sparse_sizes=(4, 4))
        adj4 = SparseTensor.from_edge_index(edge_index, value, (4, 4))
        assert torch.allclose(conv(x, adj3.t()), out1, atol=1e-6)
        assert torch.allclose(conv(x, adj4.t()), out2, atol=1e-6)

    conv.cached = True
    conv(x, edge_index)
    assert conv._cached_edge_index is not None
    assert torch.allclose(conv(x, edge_index), out1, atol=1e-6)
    assert torch.allclose(conv(x, adj1.t()), out1, atol=1e-6)

    if torch_geometric.typing.WITH_TORCH_SPARSE:
        conv(x, adj3.t())
        assert conv._cached_adj_t is not None
        assert torch.allclose(conv(x, adj3.t()), out1, atol=1e-6)


def test_gcn_conv_with_decomposed_layers():
    x = torch.randn(4, 16)
    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])

    def hook(module, inputs):
        assert inputs[0]['x_j'].size() == (10, 32 // module.decomposed_layers)

    conv = GCNConv(16, 32)
    conv.register_message_forward_pre_hook(hook)
    out1 = conv(x, edge_index)

    conv.decomposed_layers = 2
    assert conv.propagate.__module__.endswith('message_passing')
    out2 = conv(x, edge_index)
    assert torch.allclose(out1, out2)

    # (but without decomposition).

    conv.decomposed_layers = 1
    assert conv.propagate.__module__.endswith('GCNConv_propagate')


def test_gcn_conv_with_sparse_input_feature():
    x = torch.sparse_coo_tensor(
        indices=torch.tensor([[0, 0], [0, 1]]),
        values=torch.tensor([1., 1.]),
        size=torch.Size([4, 16]),
    )
    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])

    conv = GCNConv(16, 32)
    assert conv(x, edge_index).size() == (4, 32)


def test_static_gcn_conv():
    x = torch.randn(3, 4, 16)
    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])

    conv = GCNConv(16, 32)
    out = conv(x, edge_index)
    assert out.size() == (3, 4, 32)


def test_gcn_conv_error():
    with pytest.raises(ValueError, match="does not support adding self-loops"):
        GCNConv(16, 32, normalize=False, add_self_loops=True)


def test_gcn_conv_flow():
    x = torch.randn(4, 16)
    edge_index = torch.tensor([[0, 0, 0], [1, 2, 3]])

    conv = GCNConv(16, 32, flow="source_to_target")
    out1 = conv(x, edge_index)
    conv.flow = "target_to_source"
    out2 = conv(x, edge_index.flip(0))
    assert torch.allclose(out1, out2, atol=1e-6)


@pytest.mark.parametrize('requires_grad', [False, True])
@pytest.mark.parametrize('layout', [torch.sparse_coo, torch.sparse_csr])
def test_gcn_norm_gradient(requires_grad, layout):
    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])
    edge_weight = torch.ones(edge_index.size(1), requires_grad=requires_grad)
    adj = to_torch_coo_tensor(edge_index, edge_weight)
    if layout == torch.sparse_csr:
        adj = adj.to_sparse_csr()

    # TODO Sparse CSR tensor doesn't inherit `requires_grad` for PyTorch < 2.1.
    if layout == torch.sparse_csr and not WITH_PT21:
        assert not gcn_norm(adj)[0].requires_grad
    else:
        assert adj.requires_grad == gcn_norm(adj)[0].requires_grad

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 8529ae6a21d3a05d73665dec6f713a3dbe0c1def

@@ -0,0 +1,119 @@

+import pytest
+import torch
+
+import torch_geometric.typing
+from torch_geometric.nn import GCNConv
+from torch_geometric.nn.conv.gcn_conv import gcn_norm
+from torch_geometric.typing import WITH_PT21, SparseTensor
+from torch_geometric.utils import to_torch_coo_tensor, to_torch_csc_tensor
+
+
+def test_gcn_conv():
+    x = torch.randn(4, 16)
+    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])
+    value = torch.rand(edge_index.size(1))
+    adj1 = to_torch_csc_tensor(edge_index, size=(4, 4))
+    adj2 = to_torch_csc_tensor(edge_index, value, size=(4, 4))
+
+    conv = GCNConv(16, 32)
+    assert str(conv) == 'GCNConv(16, 32)'
+
+    out1 = conv(x, edge_index)
+    assert out1.size() == (4, 32)
+    assert torch.allclose(conv(x, adj1.t()), out1, atol=1e-6)
+
+    out2 = conv(x, edge_index, value)
+    assert out2.size() == (4, 32)
+    assert torch.allclose(conv(x, adj2.t()), out2, atol=1e-6)
+
+    if torch_geometric.typing.WITH_TORCH_SPARSE:
+        adj3 = SparseTensor.from_edge_index(edge_index, sparse_sizes=(4, 4))
+        adj4 = SparseTensor.from_edge_index(edge_index, value, (4, 4))
+        assert torch.allclose(conv(x, adj3.t()), out1, atol=1e-6)
+        assert torch.allclose(conv(x, adj4.t()), out2, atol=1e-6)
+
+    conv.cached = True
+    conv(x, edge_index)
+    assert conv._cached_edge_index is not None
+    assert torch.allclose(conv(x, edge_index), out1, atol=1e-6)
+    assert torch.allclose(conv(x, adj1.t()), out1, atol=1e-6)
+
+    if torch_geometric.typing.WITH_TORCH_SPARSE:
+        conv(x, adj3.t())
+        assert conv._cached_adj_t is not None
+        assert torch.allclose(conv(x, adj3.t()), out1, atol=1e-6)
+
+
+def test_gcn_conv_with_decomposed_layers():
+    x = torch.randn(4, 16)
+    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])
+
+    def hook(module, inputs):
+        assert inputs[0]['x_j'].size() == (10, 32 // module.decomposed_layers)
+
+    conv = GCNConv(16, 32)
+    conv.register_message_forward_pre_hook(hook)
+    out1 = conv(x, edge_index)
+
+    conv.decomposed_layers = 2
+    assert conv.propagate.__module__.endswith('message_passing')
+    out2 = conv(x, edge_index)
+    assert torch.allclose(out1, out2)
+
+    # (but without decomposition).
+
+    conv.decomposed_layers = 1
+    assert conv.propagate.__module__.endswith('GCNConv_propagate')
+
+
+def test_gcn_conv_with_sparse_input_feature():
+    x = torch.sparse_coo_tensor(
+        indices=torch.tensor([[0, 0], [0, 1]]),
+        values=torch.tensor([1., 1.]),
+        size=torch.Size([4, 16]),
+    )
+    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])
+
+    conv = GCNConv(16, 32)
+    assert conv(x, edge_index).size() == (4, 32)
+
+
+def test_static_gcn_conv():
+    x = torch.randn(3, 4, 16)
+    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])
+
+    conv = GCNConv(16, 32)
+    out = conv(x, edge_index)
+    assert out.size() == (3, 4, 32)
+
+
+def test_gcn_conv_error():
+    with pytest.raises(ValueError, match="does not support adding self-loops"):
+        GCNConv(16, 32, normalize=False, add_self_loops=True)
+
+
+def test_gcn_conv_flow():
+    x = torch.randn(4, 16)
+    edge_index = torch.tensor([[0, 0, 0], [1, 2, 3]])
+
+    conv = GCNConv(16, 32, flow="source_to_target")
+    out1 = conv(x, edge_index)
+    conv.flow = "target_to_source"
+    out2 = conv(x, edge_index.flip(0))
+    assert torch.allclose(out1, out2, atol=1e-6)
+
+
+@pytest.mark.parametrize('requires_grad', [False, True])
+@pytest.mark.parametrize('layout', [torch.sparse_coo, torch.sparse_csr])
+def test_gcn_norm_gradient(requires_grad, layout):
+    edge_index = torch.tensor([[0, 0, 0, 1, 2, 3], [1, 2, 3, 0, 0, 0]])
+    edge_weight = torch.ones(edge_index.size(1), requires_grad=requires_grad)
+    adj = to_torch_coo_tensor(edge_index, edge_weight)
+    if layout == torch.sparse_csr:
+        adj = adj.to_sparse_csr()
+
+    # TODO Sparse CSR tensor doesn't inherit `requires_grad` for PyTorch < 2.1.
+    if layout == torch.sparse_csr and not WITH_PT21:
+        assert not gcn_norm(adj)[0].requires_grad
+    else:
+        assert adj.requires_grad == gcn_norm(adj)[0].requires_grad
```

</details>
