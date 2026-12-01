# a2aproject/a2a-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [a2aproject/a2a-python](https://github.com/a2aproject/a2a-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/a2aproject/a2a-python/blob/bc3b0019b3d1fbbd46172e3882339cdb39949b36/CHANGELOG.md) |
| 来源版本 | `bc3b0019b3d1fbbd46172e3882339cdb39949b36` |
| 来源目录 Tree | `e9fe87f2f499f04b8109f200d3bd662c4f64d0f7` |
| 来源内容 Blob | `150167dc7e1aa2d614b2ee6e27df76700d44234f` |
| 摄取时间 | `2026-12-01T10:16:20.930187+00:00` |
| 归属层 | `protocols` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_a2aproject_a2a_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `0191d8180aadc41f52a3c6cc6c9b457b5bed986e0f6edfe32b67b1c4033ebac9` |
| 原文字节数 | `102236` |
| 原文行数 | `1067` |

## 本次变化

- 新增行数 `33`.
- 删除行数 `0`.
- 完整 Diff 字节数 `5619`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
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
- Bug Fixes
- Documentation
- [1.1.5](https://github.com/a2aproject/a2a-python/compare/v1.1.4...v1.1.5) (2026-09-21)

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/a2aproject/a2a-python/blob/bc3b0019b3d1fbbd46172e3882339cdb39949b36/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 150167dc7e1aa2d614b2ee6e27df76700d44234f

@@ -1,4 +1,37 @@

 # Changelog
+
+## [1.4.0](https://github.com/a2aproject/a2a-python/compare/v1.3.1...v1.4.0) (2026-11-30)
+
+
+### Features
+
+* add OpenTelemetry plugin ([#1536](https://github.com/a2aproject/a2a-python/issues/1536)) ([211d13a](https://github.com/a2aproject/a2a-python/commit/211d13a58ea24978e53c5a8842ed0bcaf401c8be))
+* Add plugin wrap call hooks to Client and Server plugins ([#1491](https://github.com/a2aproject/a2a-python/issues/1491)) ([12b7847](https://github.com/a2aproject/a2a-python/commit/12b7847fb8806ae4975bee11d425b4ea08066c20))
+* Add selected interface to client ([#1492](https://github.com/a2aproject/a2a-python/issues/1492)) ([c76e640](https://github.com/a2aproject/a2a-python/commit/c76e64047989d8b2eac2ce1bdde2b104c8ca5df5))
+* **server:** add opt-in rejection of requests missing a required extension ([#1482](https://github.com/a2aproject/a2a-python/issues/1482)) ([bdef0c3](https://github.com/a2aproject/a2a-python/commit/bdef0c3c036602cfdc7aedc7119fe81b77820f46))
+
+
+### Bug Fixes
+
+* **client:** decode SSE streams as UTF-8 ([#1489](https://github.com/a2aproject/a2a-python/issues/1489)) ([830049d](https://github.com/a2aproject/a2a-python/commit/830049d7cbb6c4518b4f59347266f4d8fef27c80))
+* **client:** map JSON-RPC error bodies sent with a non-2xx HTTP status ([#1476](https://github.com/a2aproject/a2a-python/issues/1476)) ([18244bb](https://github.com/a2aproject/a2a-python/commit/18244bb2a6d46864280b638c11d8b7faee465c11))
+* **client:** notify plugins when requests are cancelled ([#1532](https://github.com/a2aproject/a2a-python/issues/1532)) ([4702c54](https://github.com/a2aproject/a2a-python/commit/4702c54e52dff035b535cf8fecd484dc8e8072d0))
+* **client:** preserve REST field validation errors ([#1511](https://github.com/a2aproject/a2a-python/issues/1511)) ([ceb97f1](https://github.com/a2aproject/a2a-python/commit/ceb97f1bc1609600b6f9fa3728c2b2ce445236fb))
+* **client:** preserve rich gRPC error metadata ([#1503](https://github.com/a2aproject/a2a-python/issues/1503)) ([14db12a](https://github.com/a2aproject/a2a-python/commit/14db12aa4a1051973dd9dd59f9adfafc857dd07a))
+* **client:** raise AgentCardResolutionError for card bodies json cannot decode ([#1540](https://github.com/a2aproject/a2a-python/issues/1540)) ([ebbfba5](https://github.com/a2aproject/a2a-python/commit/ebbfba5901c4fd589c517b705ecc3e585a46ef90))
+* **client:** skip incompatible transport bindings when selecting an interface ([#1510](https://github.com/a2aproject/a2a-python/issues/1510)) ([4a96796](https://github.com/a2aproject/a2a-python/commit/4a967967c3bf32593894456cbb0aa3c1f92fb03d))
+* **compat:** accept an empty body when deleting a v0.3 REST push config ([#1502](https://github.com/a2aproject/a2a-python/issues/1502)) ([f077eb0](https://github.com/a2aproject/a2a-python/commit/f077eb0286655cb3ea6a4c0ba55bccadd91d9cb9))
+* **compat:** guard starlette imports in the v0.3 JSON-RPC adapter ([#1528](https://github.com/a2aproject/a2a-python/issues/1528)) ([af9622b](https://github.com/a2aproject/a2a-python/commit/af9622b7c0a6bd94bb6a89edd3ba3db1fefc96a8))
+* **compat:** honor ClientCallContext.timeout in the v0.3 gRPC client ([#1497](https://github.com/a2aproject/a2a-python/issues/1497)) ([06cd528](https://github.com/a2aproject/a2a-python/commit/06cd52892e456ce7e9f81f400f816a729a60dece))
+* **compat:** percent-encode ids in v0.3 REST push config delete path ([#1486](https://github.com/a2aproject/a2a-python/issues/1486)) ([270972d](https://github.com/a2aproject/a2a-python/commit/270972d01e590ec2f6d3feb9b6d8682394b39745))
+* **compat:** raise A2A errors for malformed v0.3 JSON-RPC responses ([#1435](https://github.com/a2aproject/a2a-python/issues/1435)) ([e7114a3](https://github.com/a2aproject/a2a-python/commit/e7114a3ea2c3aeaba7daec3f3e5625c28d42122a))
+* **compat:** return result: null for v0.3 pushNotificationConfig/delete ([#1481](https://github.com/a2aproject/a2a-python/issues/1481)) ([af9437f](https://github.com/a2aproject/a2a-python/commit/af9437fea8f32ac08bc7e659e4d483224d2dc561))
+* **compat:** take the task from the path in v0.3 REST push config set ([#1500](https://github.com/a2aproject/a2a-python/issues/1500)) ([d25c7f7](https://github.com/a2aproject/a2a-python/commit/d25c7f7ee273a64eae27e717d3f7b2c31e8395b0))
+* **plugins:** unwind already-run plugins on CancelledError in SequentialPluginManager ([#1525](https://github.com/a2aproject/a2a-python/issues/1525)) ([f2a24fc](https://github.com/a2aproject/a2a-python/commit/f2a24fc1d6dcc701b4675a0f149aaafad24a3dbb))
+* **rest:** serve HTTP+JSON error responses as application/a2a+json ([#1446](https://github.com/a2aproject/a2a-python/issues/1446)) ([0fc0d3a](https://github.com/a2aproject/a2a-python/commit/0fc0d3ae281e878690258fa08aeaee24847d1b35))
+* **server:** reject deeply nested ListTasks cursors ([#1513](https://github.com/a2aproject/a2a-python/issues/1513)) ([0d8ac08](https://github.com/a2aproject/a2a-python/commit/0d8ac0842958d2039f28b8cba3597b011a808961))
+* **server:** report asyncio.CancelledError to ExecutionPlugin.after_execution ([#1514](https://github.com/a2aproject/a2a-python/issues/1514)) ([b5597a2](https://github.com/a2aproject/a2a-python/commit/b5597a230d53d453137af9a260398b5629a05f4c))
+* **server:** serialize ListTasks tasks like GetTask ([#1477](https://github.com/a2aproject/a2a-python/issues/1477)) ([6025dfc](https://github.com/a2aproject/a2a-python/commit/6025dfc8ba96e73e72478f48df03fc0b5fb721a4))
 
 ## [1.3.1](https://github.com/a2aproject/a2a-python/compare/v1.3.0...v1.3.1) (2026-11-16)
```

</details>
