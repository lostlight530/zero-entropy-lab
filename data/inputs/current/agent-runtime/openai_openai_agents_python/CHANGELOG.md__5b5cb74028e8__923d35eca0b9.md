# openai/openai-agents-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/openai/openai-agents-python/blob/923d35eca0b9a52f3c9dc824070d0e608e4167cc/CHANGELOG.md) |
| 来源版本 | `923d35eca0b9a52f3c9dc824070d0e608e4167cc` |
| 来源目录 Tree | `705de267c71a5e5467cdbb7cdfa803f102953379` |
| 来源内容 Blob | `5b5cb74028e8056d1d7ac05dc6c989c317d96a1b` |
| 摄取时间 | `2026-12-01T10:16:24.090194+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `074fdb81bd4d461b1d0bfa3d4c69a493dca389c8e8442d4e83845229dca34487` |
| 原文字节数 | `76401` |
| 原文行数 | `377` |

## 本次变化

- 新增行数 `20`.
- 删除行数 `0`.
- 完整 Diff 字节数 `3641`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [0.26.1](https://github.com/openai/openai-agents-python/compare/v0.26.0...v0.26.1) (2026-11-30)
- Bug Fixes
- [0.26.0](https://github.com/openai/openai-agents-python/compare/v0.25.0...v0.26.0) (2026-11-24)
- Features
- Bug Fixes
- [0.25.0](https://github.com/openai/openai-agents-python/compare/v0.24.0...v0.25.0) (2026-11-17)
- Features
- Bug Fixes
- [0.24.0](https://github.com/openai/openai-agents-python/compare/v0.23.1...v0.24.0) (2026-10-15)
- Features
- Bug Fixes
- [0.23.1](https://github.com/openai/openai-agents-python/compare/v0.23.0...v0.23.1) (2026-10-02)
- Bug Fixes
- [0.23.0](https://github.com/openai/openai-agents-python/compare/v0.22.3...v0.23.0) (2026-10-01)
- Features
- Bug Fixes

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/openai/openai-agents-python/blob/923d35eca0b9a52f3c9dc824070d0e608e4167cc/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 5b5cb74028e8056d1d7ac05dc6c989c317d96a1b

@@ -1,4 +1,24 @@

 # Changelog
+
+## [0.26.1](https://github.com/openai/openai-agents-python/compare/v0.26.0...v0.26.1) (2026-11-30)
+
+
+### Bug Fixes
+
+* **deps:** update httpx2 requirement from &gt;=2.16.0 to &gt;=2.16.2 in /examples/realtime/twilio ([#6196](https://github.com/openai/openai-agents-python/issues/6196)) ([cd68216](https://github.com/openai/openai-agents-python/commit/cd68216a09844ba37fc5e0bcaf56a07121ae251c))
+* **deps:** update httpx2 requirement from &gt;=2.16.0 to &gt;=2.16.2 in /examples/realtime/twilio_sip ([#6198](https://github.com/openai/openai-agents-python/issues/6198)) ([0d10b5d](https://github.com/openai/openai-agents-python/commit/0d10b5d5a619103b0c2256c596816b74dbdd1aa4))
+* **deps:** update httpx2 requirement in /examples/realtime/twilio ([cd68216](https://github.com/openai/openai-agents-python/commit/cd68216a09844ba37fc5e0bcaf56a07121ae251c))
+* **deps:** update httpx2 requirement in /examples/realtime/twilio_sip ([0d10b5d](https://github.com/openai/openai-agents-python/commit/0d10b5d5a619103b0c2256c596816b74dbdd1aa4))
+* **deps:** update openai requirement from &lt;4,&gt;=3.48.0 to &gt;=3.52.0,&lt;4 in /examples/realtime/twilio_sip ([#6200](https://github.com/openai/openai-agents-python/issues/6200)) ([4e162c7](https://github.com/openai/openai-agents-python/commit/4e162c79a4a951c6fc8b698d5c8279c1963c099b))
+* **deps:** update openai requirement in /examples/realtime/twilio_sip ([4e162c7](https://github.com/openai/openai-agents-python/commit/4e162c79a4a951c6fc8b698d5c8279c1963c099b))
+* **deps:** update python-multipart requirement ([1b56a40](https://github.com/openai/openai-agents-python/commit/1b56a403b8e2e8dcc86c50717226f841c4d3062e))
+* **deps:** update python-multipart requirement from &gt;=0.0.33 to &gt;=0.0.34 in /examples/realtime/twilio ([#6197](https://github.com/openai/openai-agents-python/issues/6197)) ([1b56a40](https://github.com/openai/openai-agents-python/commit/1b56a403b8e2e8dcc86c50717226f841c4d3062e))
+* Keep placeholder response IDs out of continuation and compaction ([#6258](https://github.com/openai/openai-agents-python/issues/6258)) ([39bf318](https://github.com/openai/openai-agents-python/commit/39bf3183c04675a2685a3e16de366b6d22e746ce))
+* **memory:** Match SQLite branch content in the copy transaction ([#6259](https://github.com/openai/openai-agents-python/issues/6259)) ([080369d](https://github.com/openai/openai-agents-python/commit/080369d893d298d5ca1e900b871c1f7753cdd880))
+* Preserve annotated recursive references and wrap non-object RootModel outputs ([#6251](https://github.com/openai/openai-agents-python/issues/6251)) ([e1969b8](https://github.com/openai/openai-agents-python/commit/e1969b87a8cc90cb033b35b6872e1cd35f270909))
+* Preserve named function choices in streamed Chat Completions ([#6256](https://github.com/openai/openai-agents-python/issues/6256)) ([653fea2](https://github.com/openai/openai-agents-python/commit/653fea215a0292d38ea840c5dbaaa4de9f449e83))
+* Replay Chat Completions handoffs with null reasoning content ([#6254](https://github.com/openai/openai-agents-python/issues/6254)) ([6a088af](https://github.com/openai/openai-agents-python/commit/6a088afb1efe40e371646006407641e80ae3bd8d))
+* Stream quoted, Chinese, and Japanese sentences before the voice turn ends ([#6250](https://github.com/openai/openai-agents-python/issues/6250)) ([693aa22](https://github.com/openai/openai-agents-python/commit/693aa22d5586addd7a5283dcc66258dc58f8c175))
 
 ## [0.26.0](https://github.com/openai/openai-agents-python/compare/v0.25.0...v0.26.0) (2026-11-24)
```

</details>
