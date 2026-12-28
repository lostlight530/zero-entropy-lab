# deepseek-ai/DeepInfer · tests/unit/test_model_path.py

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) |
| 来源文件 | [tests/unit/test_model_path.py](https://github.com/deepseek-ai/DeepInfer/blob/cdd32f0ce5827ccdb817745d961d27c5353ec61e/tests/unit/test_model_path.py) |
| 来源版本 | `cdd32f0ce5827ccdb817745d961d27c5353ec61e` |
| 来源目录 Tree | `3dfd6052c08a98f39b0202e1422e52e1019e563d` |
| 来源内容 Blob | `9f9f43a2ec172de9ceb76dc1628cdfea2a9d7b0f` |
| 摄取时间 | `2026-12-28T08:56:05.756830+00:00` |
| 归属层 | `model-execution` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/deepseek_ai_deepinfer/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64` |
| 记忆实体 | `external_doc_deepseek_ai_deepinfer_tests_unit_test_model_path_py` |

## 本次变化

- 新增行数 `22`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- 未发现 Markdown 标题.

<details>
<summary>展开完整外部原文</summary>

import os
import sys

import pytest

from examples import _config

pytestmark = [pytest.mark.ci, pytest.mark.ci_npu]


def test_ascend_device_selection_precedes_modelscope_import(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(_config, "accelerator_kind", lambda: "ascend")
    monkeypatch.setattr(_config, "get_actual_num_gpus", lambda: 2)
    monkeypatch.setenv("ASCEND_RT_VISIBLE_DEVICES", "0,1")
    monkeypatch.setenv("DEVICE_OFFSET", "0")
    monkeypatch.setenv("DEEPINFER_USE_MODELSCOPE", "1")

    # Stop at the import where ModelScope can initialize ACL, before any download or engine startup.
    monkeypatch.setitem(sys.modules, "modelscope", None)
    with pytest.raises(ImportError, match="pip install modelscope"):
        _config.create_llm("org/model", engine_rank=1, ep_size=2)
    assert os.environ["ASCEND_RT_VISIBLE_DEVICES"] == "1"

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 9f9f43a2ec172de9ceb76dc1628cdfea2a9d7b0f

@@ -0,0 +1,22 @@

+import os
+import sys
+
+import pytest
+
+from examples import _config
+
+pytestmark = [pytest.mark.ci, pytest.mark.ci_npu]
+
+
+def test_ascend_device_selection_precedes_modelscope_import(monkeypatch: pytest.MonkeyPatch) -> None:
+    monkeypatch.setattr(_config, "accelerator_kind", lambda: "ascend")
+    monkeypatch.setattr(_config, "get_actual_num_gpus", lambda: 2)
+    monkeypatch.setenv("ASCEND_RT_VISIBLE_DEVICES", "0,1")
+    monkeypatch.setenv("DEVICE_OFFSET", "0")
+    monkeypatch.setenv("DEEPINFER_USE_MODELSCOPE", "1")
+
+    # Stop at the import where ModelScope can initialize ACL, before any download or engine startup.
+    monkeypatch.setitem(sys.modules, "modelscope", None)
+    with pytest.raises(ImportError, match="pip install modelscope"):
+        _config.create_llm("org/model", engine_rank=1, ep_size=2)
+    assert os.environ["ASCEND_RT_VISIBLE_DEVICES"] == "1"
```

</details>
