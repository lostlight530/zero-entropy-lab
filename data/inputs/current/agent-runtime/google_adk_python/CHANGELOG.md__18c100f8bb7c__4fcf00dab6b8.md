# google/adk-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [google/adk-python](https://github.com/google/adk-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/google/adk-python/blob/4fcf00dab6b8b7ae099399bdb245818ff72277ae/CHANGELOG.md) |
| 来源版本 | `4fcf00dab6b8b7ae099399bdb245818ff72277ae` |
| 来源目录 Tree | `a9acd43e46ada4e0695327b24b35a8a7b66dc36f` |
| 来源内容 Blob | `18c100f8bb7c6734e33da1dcea01205bfa272464` |
| 摄取时间 | `2026-12-11T11:14:12.737618+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_google_adk_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `29cc80adfa7c3ac0190cc0a168cc5d4857276c2f6d9e05487616fa5c375aa662` |
| 原文字节数 | `660521` |
| 原文行数 | `5066` |

## 本次变化

- 新增行数 `17`.
- 删除行数 `0`.
- 完整 Diff 字节数 `1625`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [2.16.1](https://github.com/google/adk-python/compare/v2.16.0...v2.16.1) (2026-12-09)
- Highlights
- Bug Fixes
- [2.16.0](https://github.com/google/adk-python/compare/v2.15.1...v2.16.0) (2026-12-03)
- Highlights
- Breaking changes
- Behavior changes
- Features
- Bug Fixes
- Performance Improvements
- Documentation
- [2.15.1](https://github.com/google/adk-python/compare/v2.15.0...v2.15.1) (2026-11-24)
- Highlights
- Bug Fixes
- [2.15.0](https://github.com/google/adk-python/compare/v2.14.1...v2.15.0) (2026-11-19)
- Highlights
- Breaking changes
- Behavior changes
- Features
- Bug Fixes
- Performance Improvements
- Documentation
- [2.14.1](https://github.com/google/adk-python/compare/v2.14.0...v2.14.1) (2026-11-12)

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/google/adk-python/blob/4fcf00dab6b8b7ae099399bdb245818ff72277ae/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 18c100f8bb7c6734e33da1dcea01205bfa272464

@@ -1,4 +1,21 @@

 # Changelog
+
+## [2.16.1](https://github.com/google/adk-python/compare/v2.16.0...v2.16.1) (2026-12-09)
+
+
+### Highlights
+
+This release improves authentication resilience for API toolsets through automatic credential reloading and ensures forward compatibility for future Gemini Live models.
+
+* **Live**: Enjoy seamless support for Gemini 4 and later Live models out of the box. ([3e4a6a7](https://github.com/google/adk-python/commit/3e4a6a732bd91e97d6233f42e38642317e6d9d1a))
+* **Tools**: Avoid unexpected authentication failures with automatic reloads of mTLS certificates and service account tokens upon 401 errors. ([7296be4](https://github.com/google/adk-python/commit/7296be4605269e3bccce2af95ad07f65bc645d62))
+* **Tools**: Maintain uninterrupted service in GoogleApiToolset when mTLS client certificates are rotated. ([2cd8530](https://github.com/google/adk-python/commit/2cd85304c7a36734c4f547beeac4a792ad6d4c36))
+
+### Bug Fixes
+
+* **live:** use the Gemini 3 Live handling for Gemini 4 and later Live models ([3e4a6a7](https://github.com/google/adk-python/commit/3e4a6a732bd91e97d6233f42e38642317e6d9d1a))
+* **tools:** reload mTLS cert and service account token on 401 ([7296be4](https://github.com/google/adk-python/commit/7296be4605269e3bccce2af95ad07f65bc645d62))
+* **tools:** reload rotated mTLS client certs in GoogleApiToolset ([2cd8530](https://github.com/google/adk-python/commit/2cd85304c7a36734c4f547beeac4a792ad6d4c36))
 
 ## [2.16.0](https://github.com/google/adk-python/compare/v2.15.1...v2.16.0) (2026-12-03)
```

</details>
