# openai/openai-agents-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/openai/openai-agents-python/blob/d5a7db6e8aa9d8850c646633fcfaba17a102e5f8/CHANGELOG.md) |
| 来源版本 | `d5a7db6e8aa9d8850c646633fcfaba17a102e5f8` |
| 来源目录 Tree | `96a9853588a333a0cb5f91f495eb5ec93121610b` |
| 来源内容 Blob | `77465cb5749ffaf58a06a979f9a1bdbafcb94067` |
| 摄取时间 | `2026-12-02T17:04:54.275319+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `3026391352260c1a6384dc7a56c24ef8be0d876b9f6636bc72cbb64aa07fa0b9` |
| 原文字节数 | `79154` |
| 原文行数 | `395` |

## 本次变化

- 新增行数 `18`.
- 删除行数 `0`.
- 完整 Diff 字节数 `2965`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [0.26.2](https://github.com/openai/openai-agents-python/compare/v0.26.1...v0.26.2) (2026-12-01)
- Bug Fixes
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

- [按固定源提交读取完整原文](https://github.com/openai/openai-agents-python/blob/d5a7db6e8aa9d8850c646633fcfaba17a102e5f8/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 77465cb5749ffaf58a06a979f9a1bdbafcb94067

@@ -1,4 +1,22 @@

 # Changelog
+
+## [0.26.2](https://github.com/openai/openai-agents-python/compare/v0.26.1...v0.26.2) (2026-12-01)
+
+
+### Bug Fixes
+
+* clean the session window when a compaction wrapper's store applies the limit ([81d25ba](https://github.com/openai/openai-agents-python/commit/81d25ba6af32509ce021caac8f1e73d6444e6ca6))
+* **deps:** bump actions/create-github-app-token from 3.3.0 to 3.4.0 ([#6301](https://github.com/openai/openai-agents-python/issues/6301)) ([229d04d](https://github.com/openai/openai-agents-python/commit/229d04d6cf158dc134690d024a5e2bf7cbd81e29))
+* **deps:** bump actions/upload-artifact from 7.0.1 to 7.0.2 ([#6302](https://github.com/openai/openai-agents-python/issues/6302)) ([1d230d1](https://github.com/openai/openai-agents-python/commit/1d230d1518ed5b1bd71ca676dcc7faf99f79e8d5))
+* **deps:** bump astral-sh/setup-uv from 10.3.2 to 10.4.0 ([#6300](https://github.com/openai/openai-agents-python/issues/6300)) ([65c19e7](https://github.com/openai/openai-agents-python/commit/65c19e721a5732146366c1d78a9ccc4b192438ed))
+* **deps:** bump pypa/gh-action-pypi-publish from 1.14.2 to 1.14.3 ([#6303](https://github.com/openai/openai-agents-python/issues/6303)) ([923d35e](https://github.com/openai/openai-agents-python/commit/923d35eca0b9a52f3c9dc824070d0e608e4167cc))
+* **deps:** bump the codeql group with 2 updates ([#6299](https://github.com/openai/openai-agents-python/issues/6299)) ([f93ce98](https://github.com/openai/openai-agents-python/commit/f93ce987adf8c09495d0bc8a47cd4454a8715f1a))
+* **deps:** update openai requirement from &lt;4,&gt;=3.52.0 to &gt;=3.58.0,&lt;4 in /examples/realtime/twilio_sip ([#6304](https://github.com/openai/openai-agents-python/issues/6304)) ([47d0352](https://github.com/openai/openai-agents-python/commit/47d03529ca0a1a37cece47022e50b73029c0ca26))
+* **deps:** update openai requirement in /examples/realtime/twilio_sip ([47d0352](https://github.com/openai/openai-agents-python/commit/47d03529ca0a1a37cece47022e50b73029c0ca26))
+* preserve per-call decisions when changing tool approval defaults ([f59a089](https://github.com/openai/openai-agents-python/commit/f59a0893ecd23ce31efae9f258510031e7fea94d))
+* **sandbox:** omit unmaterialized eager skills when manifest owns skills path ([#6146](https://github.com/openai/openai-agents-python/issues/6146)) ([6d1e385](https://github.com/openai/openai-agents-python/commit/6d1e385d7010dec25cbbbbf5ab8ee4a80dcc9091))
+* **sandbox:** resend the same Cloudflare workspace archive on hydrate retry ([8949a45](https://github.com/openai/openai-agents-python/commit/8949a452456ad44da8714641853b19e82fabc68e))
+* use max_completion_tokens for official Chat Completions ([4c29ee6](https://github.com/openai/openai-agents-python/commit/4c29ee6ac6548783a20272636d1982376c8adec7))
 
 ## [0.26.1](https://github.com/openai/openai-agents-python/compare/v0.26.0...v0.26.1) (2026-11-30)
```

</details>
