# a2aproject/a2a-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [a2aproject/a2a-python](https://github.com/a2aproject/a2a-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/a2aproject/a2a-python/blob/30c76b0d25a1f49bdc548466ebcc42ab9f740c11/CHANGELOG.md) |
| 来源版本 | `30c76b0d25a1f49bdc548466ebcc42ab9f740c11` |
| 来源目录 Tree | `918749ccfdc9d0eb369bbb75ddf0006215cd2e34` |
| 来源内容 Blob | `9ad51f25521acce126477a7643417f087420690e` |
| 摄取时间 | `2026-12-09T06:15:19.647686+00:00` |
| 归属层 | `protocols` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_a2aproject_a2a_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `1a1147a99af75a71e952df1835744c5daf33d0e13c8d8e5dbc2bb0232f736eb5` |
| 原文字节数 | `105840` |
| 原文行数 | `1092` |

## 本次变化

- 新增行数 `25`.
- 删除行数 `0`.
- 完整 Diff 字节数 `3814`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [1.4.1](https://github.com/a2aproject/a2a-python/compare/v1.4.0...v1.4.1) (2026-12-08)
- Features
- Bug Fixes
- [1.4.0](https://github.com/a2aproject/a2a-python/compare/v1.3.1...v1.4.0) (2026-11-30)
- Features
- Bug Fixes
- [1.3.1](https://github.com/a2aproject/a2a-python/compare/v1.3.0...v1.3.1) (2026-11-16)
- Features
- Bug Fixes
- [1.3.0](https://github.com/a2aproject/a2a-python/compare/v1.2.3...v1.3.0) (2026-10-27)
- Features
- Bug Fixes
- Documentation
- Miscellaneous Chores
- [1.2.3](https://github.com/a2aproject/a2a-python/compare/v1.2.2...v1.2.3) (2026-10-17)
- Bug Fixes
- [1.2.2](https://github.com/a2aproject/a2a-python/compare/v1.2.1...v1.2.2) (2026-10-03)
- Features
- Bug Fixes
- [1.2.1](https://github.com/a2aproject/a2a-python/compare/v1.2.0...v1.2.1) (2026-09-30)
- Bug Fixes
- [1.2.0](https://github.com/a2aproject/a2a-python/compare/v1.1.5...v1.2.0) (2026-09-29)
- Features

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/a2aproject/a2a-python/blob/30c76b0d25a1f49bdc548466ebcc42ab9f740c11/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 9ad51f25521acce126477a7643417f087420690e

@@ -1,4 +1,29 @@

 # Changelog
+
+## [1.4.1](https://github.com/a2aproject/a2a-python/compare/v1.4.0...v1.4.1) (2026-12-08)
+
+
+### Features
+
+* **server:** check required extensions on every method ([#1518](https://github.com/a2aproject/a2a-python/issues/1518)) ([e7d46cd](https://github.com/a2aproject/a2a-python/commit/e7d46cdf5d4cb20e2afac9a73a345172cc654220))
+
+
+### Bug Fixes
+
+* **client:** keep send-message defaults local to each request ([#1550](https://github.com/a2aproject/a2a-python/issues/1550)) ([bc3b001](https://github.com/a2aproject/a2a-python/commit/bc3b0019b3d1fbbd46172e3882339cdb39949b36))
+* **client:** match exact media type before parsing SSE responses ([#1562](https://github.com/a2aproject/a2a-python/issues/1562)) ([682bc65](https://github.com/a2aproject/a2a-python/commit/682bc6586db0508631d18015b14a02b47bfb33bd))
+* **client:** parse v0.3 agent cards that list several OAuth flows ([#1535](https://github.com/a2aproject/a2a-python/issues/1535)) ([23df779](https://github.com/a2aproject/a2a-python/commit/23df77945c8e3c57467cbc97272774b2490bd69a))
+* **client:** raise A2A errors for deeply nested JSON bodies ([#1569](https://github.com/a2aproject/a2a-python/issues/1569)) ([81d227b](https://github.com/a2aproject/a2a-python/commit/81d227b3c28ddf9e928f163dae30dc0db7db0d19))
+* **compat:** map v0.3 JSON-RPC error bodies sent with a non-2xx status ([#1519](https://github.com/a2aproject/a2a-python/issues/1519)) ([84f65ee](https://github.com/a2aproject/a2a-python/commit/84f65ee712c9c73728f10ce14980e1178caff20e))
+* **compat:** recognize v0.3 artifact updates that omit kind ([#1585](https://github.com/a2aproject/a2a-python/issues/1585)) ([0038d8f](https://github.com/a2aproject/a2a-python/commit/0038d8ff0a6ba78598988b0681f48c8f3fe050f8))
+* **db-cli:** accept '%' in the database URL and table options ([#1572](https://github.com/a2aproject/a2a-python/issues/1572)) ([0938cb6](https://github.com/a2aproject/a2a-python/commit/0938cb68978d8fd65bd73d265afeb867b7c12a64))
+* **plugins:** don't fail calls on interface URLs without a valid port ([#1573](https://github.com/a2aproject/a2a-python/issues/1573)) ([c357a8f](https://github.com/a2aproject/a2a-python/commit/c357a8f20a9e466dadf79d99c450fa68360bb694))
+* **server:** keep the tenant set by the context builder ([#1645](https://github.com/a2aproject/a2a-python/issues/1645)) ([16d0b5e](https://github.com/a2aproject/a2a-python/commit/16d0b5e0efa89cc074ef9aa3b8d7fbf8cbbfa85e))
+* **server:** pass a per-request copy of the agent card to card modifiers ([#1587](https://github.com/a2aproject/a2a-python/issues/1587)) ([3cf42e4](https://github.com/a2aproject/a2a-python/commit/3cf42e41727d944c91c636a1139ee696f2b3172b))
+* **server:** retire ActiveTask when startup is cancelled ([#1555](https://github.com/a2aproject/a2a-python/issues/1555)) ([3d63d15](https://github.com/a2aproject/a2a-python/commit/3d63d15f9627e38fdc14524e2cd8bbc8a20373ea))
+* **server:** return a parse error for a deeply nested JSON-RPC body ([#1568](https://github.com/a2aproject/a2a-python/issues/1568)) ([ada2166](https://github.com/a2aproject/a2a-python/commit/ada2166abe17156031ca8024d6746dc3f786edb3))
+* **server:** write v0.3-format rows to a custom table_name ([#1544](https://github.com/a2aproject/a2a-python/issues/1544)) ([e8de541](https://github.com/a2aproject/a2a-python/commit/e8de5418e697c3c6e13e9c0f9a537e15befda737))
+* **utils:** close underlying async generator when rest_stream_error_handler wrapper closes ([#1526](https://github.com/a2aproject/a2a-python/issues/1526)) ([1ff3d93](https://github.com/a2aproject/a2a-python/commit/1ff3d93fc024290315e67d87504565520ce6029b))
 
 ## [1.4.0](https://github.com/a2aproject/a2a-python/compare/v1.3.1...v1.4.0) (2026-11-30)
```

</details>
