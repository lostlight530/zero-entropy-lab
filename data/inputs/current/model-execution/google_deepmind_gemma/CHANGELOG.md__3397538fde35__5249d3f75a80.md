# google-deepmind/gemma · CHANGELOG.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [google-deepmind/gemma](https://github.com/google-deepmind/gemma) |
| 来源文件 | [CHANGELOG.md](https://github.com/google-deepmind/gemma/blob/5249d3f75a803586b8a8a676065ac8d4c5ccd53b/CHANGELOG.md) |
| 来源版本 | `5249d3f75a803586b8a8a676065ac8d4c5ccd53b` |
| 来源目录 Tree | `d8125761e8882e5c7732e327367c7eabb72b149d` |
| 来源内容 Blob | `3397538fde353aab51a1d66c445c035647ae52ca` |
| 摄取时间 | `2026-12-28T08:55:51.915930+00:00` |
| 归属层 | `model-execution` |
| 科研内容核验 | `NOT_ASSESSED` |
| 上游声明保管 | `inputs/source-notices/google_deepmind_gemma/`（按原始 Blob 分级） |
| 上游声明身份 | `LICENSE@d645695673349e3947e8e5ae42332d0ac3164cd7` |
| 记忆实体 | `external_doc_google_deepmind_gemma_changelog_md` |

## 本次变化

- 新增行数 `46`.
- 删除行数 `0`.
- 除明确排除的展示噪声外，来源 Blob 变化时生成新快照，规范哈希相同不代表原文等价.
- 本流程对科研内容未独立核验，固定来源身份不等于科研有效性.

## 阅读导航

- Changelog
- [Unreleased]
- [4.1.0] - 2026-06-11
- [4.0.1] - 2026-05-20
- [4.0.0] - 2026-04-17
- [1.0.0] - 2022-01-01

<details>
<summary>展开完整外部原文</summary>

# Changelog

<!--

Changelog follow the https://keepachangelog.com/ standard (at least the headers)

This allow to:

* auto-parsing release notes during the automated releases from github-action:
  https://github.com/marketplace/actions/pypi-github-auto-release
* Have clickable headers in the rendered markdown

To release a new version (e.g. from `1.0.0` -> `2.0.0`):

* Create a new `# [2.0.0] - YYYY-MM-DD` header and add the current
  `[Unreleased]` notes.
* At the end of the file:
  * Define the new link url:
  `[2.0.0]: https://github.com/google-deepmind/gemma/compare/v1.0.0...v2.0.0`
  * Update the `[Unreleased]` url: `v1.0.0...HEAD` -> `v2.0.0...HEAD`

-->

## [Unreleased]

## [4.1.0] - 2026-06-11

- Release Diffusion Gemma

## [4.0.1] - 2026-05-20

- Fix `dialog` dependency requirement to be `>= 1.1.0`.

## [4.0.0] - 2026-04-17

* Add Gemma 4.

## [1.0.0] - 2022-01-01

* Initial release

[Unreleased]: https://github.com/google-deepmind/gemma/compare/v4.1.0...HEAD
[4.1.0]: https://github.com/google-deepmind/gemma/compare/v4.0.1...v4.1.0
[4.0.1]: https://github.com/google-deepmind/gemma/compare/v4.0.0...v4.0.1
[4.0.0]: https://github.com/google-deepmind/gemma/compare/v0.1.0...v4.0.0
[1.0.0]: https://github.com/google-deepmind/gemma/releases/tag/v0.1.0

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ 3397538fde353aab51a1d66c445c035647ae52ca

@@ -0,0 +1,46 @@

+# Changelog
+
+<!--
+
+Changelog follow the https://keepachangelog.com/ standard (at least the headers)
+
+This allow to:
+
+* auto-parsing release notes during the automated releases from github-action:
+  https://github.com/marketplace/actions/pypi-github-auto-release
+* Have clickable headers in the rendered markdown
+
+To release a new version (e.g. from `1.0.0` -> `2.0.0`):
+
+* Create a new `# [2.0.0] - YYYY-MM-DD` header and add the current
+  `[Unreleased]` notes.
+* At the end of the file:
+  * Define the new link url:
+  `[2.0.0]: https://github.com/google-deepmind/gemma/compare/v1.0.0...v2.0.0`
+  * Update the `[Unreleased]` url: `v1.0.0...HEAD` -> `v2.0.0...HEAD`
+
+-->
+
+## [Unreleased]
+
+## [4.1.0] - 2026-06-11
+
+- Release Diffusion Gemma
+
+## [4.0.1] - 2026-05-20
+
+- Fix `dialog` dependency requirement to be `>= 1.1.0`.
+
+## [4.0.0] - 2026-04-17
+
+* Add Gemma 4.
+
+## [1.0.0] - 2022-01-01
+
+* Initial release
+
+[Unreleased]: https://github.com/google-deepmind/gemma/compare/v4.1.0...HEAD
+[4.1.0]: https://github.com/google-deepmind/gemma/compare/v4.0.1...v4.1.0
+[4.0.1]: https://github.com/google-deepmind/gemma/compare/v4.0.0...v4.0.1
+[4.0.0]: https://github.com/google-deepmind/gemma/compare/v0.1.0...v4.0.0
+[1.0.0]: https://github.com/google-deepmind/gemma/releases/tag/v0.1.0
```

</details>
