# openai/openai-agents-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/openai/openai-agents-python/blob/0b61afb89e726bc9d9e45b6a4d6299d4020a9b6e/CHANGELOG.md) |
| 来源版本 | `0b61afb89e726bc9d9e45b6a4d6299d4020a9b6e` |
| 来源目录 Tree | `1a783227fe8925bf96cf978bd3249b657b3a0890` |
| 来源内容 Blob | `d81411376df638d55fa1419aafc04c5012eeb37a` |
| 摄取时间 | `2026-12-10T10:02:23.873685+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `49e880a69e43fddbf352992102749f2461980ebfb18c4a050d4bba8c75eb5dfa` |
| 原文字节数 | `91269` |
| 原文行数 | `456` |

## 本次变化

- 新增行数 `61`.
- 删除行数 `0`.
- 完整 Diff 字节数 `12370`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [0.27.0](https://github.com/openai/openai-agents-python/compare/v0.26.2...v0.27.0) (2026-12-09)
- Features
- Bug Fixes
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

- [按固定源提交读取完整原文](https://github.com/openai/openai-agents-python/blob/0b61afb89e726bc9d9e45b6a4d6299d4020a9b6e/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ d81411376df638d55fa1419aafc04c5012eeb37a

@@ -1,4 +1,65 @@

 # Changelog
+
+## [0.27.0](https://github.com/openai/openai-agents-python/compare/v0.26.2...v0.27.0) (2026-12-09)
+
+
+### Features
+
+* **realtime:** include the call ID in tool start and end events ([#6450](https://github.com/openai/openai-agents-python/issues/6450)) ([383b222](https://github.com/openai/openai-agents-python/commit/383b222ceacb76ef3f406bb365658337f66c6aa9))
+* **tracing:** let processors opt in to function tool call IDs ([#6526](https://github.com/openai/openai-agents-python/issues/6526)) ([82a5816](https://github.com/openai/openai-agents-python/commit/82a58166a54666fd5c9db9b0667d82bd40371ef2))
+
+
+### Bug Fixes
+
+* **ci:** disable persisted checkout credentials in test jobs ([#6328](https://github.com/openai/openai-agents-python/issues/6328)) ([b5ee3d5](https://github.com/openai/openai-agents-python/commit/b5ee3d582f31556b5bd92f26fc2b7aeb20901435))
+* close sequential MCP connections in reverse order after a retry ([#6512](https://github.com/openai/openai-agents-python/issues/6512)) ([28eba92](https://github.com/openai/openai-agents-python/commit/28eba92364400c7b58f4b789ee463c047dbdcb42))
+* **deps-dev:** bump aiosqlite from 0.21.0 to 0.22.1 ([#6551](https://github.com/openai/openai-agents-python/issues/6551)) ([5c0bcd3](https://github.com/openai/openai-agents-python/commit/5c0bcd39da9d1c19d92a24896fd93444b247818f))
+* **deps-dev:** bump fastapi from 0.162.2 to 0.162.5 ([#6552](https://github.com/openai/openai-agents-python/issues/6552)) ([38e4012](https://github.com/openai/openai-agents-python/commit/38e4012f5a0ae5539d1b5357eacc3bf0e8d92f01))
+* **deps-dev:** bump mkdocs-static-i18n from 1.3.0 to 1.3.1 ([#6553](https://github.com/openai/openai-agents-python/issues/6553)) ([aebf996](https://github.com/openai/openai-agents-python/commit/aebf9960d21ec4097b8f45d540c2d73fb744904f))
+* **deps-dev:** bump mypy from 1.17.1 to 2.4.1 ([#6204](https://github.com/openai/openai-agents-python/issues/6204)) ([e909183](https://github.com/openai/openai-agents-python/commit/e9091830fe73b22a9ca638da9ba06f4cb3c38668))
+* **deps-dev:** bump playwright from 1.63.0 to 1.65.2 ([#6202](https://github.com/openai/openai-agents-python/issues/6202)) ([5538dc9](https://github.com/openai/openai-agents-python/commit/5538dc9b811db33ffd8a42ce789020fc2f61a072))
+* **deps-dev:** bump pyright from 1.1.408 to 1.1.414 ([#6203](https://github.com/openai/openai-agents-python/issues/6203)) ([35960d3](https://github.com/openai/openai-agents-python/commit/35960d3b1c30fe9b0510767a07cfaca43cb87338))
+* **deps:** update fastapi requirement from &gt;=0.162.2 to &gt;=0.163.1 in /examples/realtime/twilio_sip ([#6199](https://github.com/openai/openai-agents-python/issues/6199)) ([0246764](https://github.com/openai/openai-agents-python/commit/0246764fdd08957927601ad544dd6287a00387d8))
+* **deps:** update fastapi requirement from &gt;=0.163.1 to &gt;=0.165.0 in /examples/realtime/twilio_sip ([#6547](https://github.com/openai/openai-agents-python/issues/6547)) ([41e76b1](https://github.com/openai/openai-agents-python/commit/41e76b13b96c62101dab381d9590df2941747afe))
+* **deps:** update fastapi requirement in /examples/realtime/twilio_sip ([41e76b1](https://github.com/openai/openai-agents-python/commit/41e76b13b96c62101dab381d9590df2941747afe))
+* **deps:** update httpx2 requirement from &gt;=2.16.2 to &gt;=2.17.0 in /examples/realtime/twilio ([#6546](https://github.com/openai/openai-agents-python/issues/6546)) ([64c4e96](https://github.com/openai/openai-agents-python/commit/64c4e96f0acba7e6e6b1166f95bbfbfadfce863b))
+* **deps:** update httpx2 requirement from &gt;=2.16.2 to &gt;=2.17.0 in /examples/realtime/twilio_sip ([#6550](https://github.com/openai/openai-agents-python/issues/6550)) ([44b1a40](https://github.com/openai/openai-agents-python/commit/44b1a400e71a7ad380f6f167d7eef99624aa097b))
+* **deps:** update httpx2 requirement in /examples/realtime/twilio ([64c4e96](https://github.com/openai/openai-agents-python/commit/64c4e96f0acba7e6e6b1166f95bbfbfadfce863b))
+* **deps:** update httpx2 requirement in /examples/realtime/twilio_sip ([44b1a40](https://github.com/openai/openai-agents-python/commit/44b1a400e71a7ad380f6f167d7eef99624aa097b))
+* **deps:** update openai requirement from &lt;4,&gt;=3.58.0 to &gt;=3.61.0,&lt;4 in /examples/realtime/twilio_sip ([#6548](https://github.com/openai/openai-agents-python/issues/6548)) ([97a7097](https://github.com/openai/openai-agents-python/commit/97a70970fb781a9df1ecb4795b29fcecdc787c8c))
+* **deps:** update openai requirement in /examples/realtime/twilio_sip ([97a7097](https://github.com/openai/openai-agents-python/commit/97a70970fb781a9df1ecb4795b29fcecdc787c8c))
+* **deps:** update uvicorn requirement from &gt;=0.54.0 to &gt;=0.55.0 in /examples/realtime/twilio_sip ([#6549](https://github.com/openai/openai-agents-python/issues/6549)) ([fc340d3](https://github.com/openai/openai-agents-python/commit/fc340d376c4f568adb907989ba73c17698fdd5f8))
+* escape terminal control characters in run error details ([#6395](https://github.com/openai/openai-agents-python/issues/6395)) ([fb6c641](https://github.com/openai/openai-agents-python/commit/fb6c641974f5bc9090ba71b99a794a17012a1163))
+* keep one pending approval per child call after a partial rejection ([#6479](https://github.com/openai/openai-agents-python/issues/6479)) ([8432d39](https://github.com/openai/openai-agents-python/commit/8432d392c3053ed91a7472b732a9bd03c25eb357))
+* **mcp:** explain closed stdio connections in tracebacks ([#6452](https://github.com/openai/openai-agents-python/issues/6452)) ([c2c518f](https://github.com/openai/openai-agents-python/commit/c2c518f991c0abe0df97289a05f2f6cf0d11a1e3))
+* **mcp:** keep HTTP sessions usable after same-origin redirects ([#6396](https://github.com/openai/openai-agents-python/issues/6396)) ([be61950](https://github.com/openai/openai-agents-python/commit/be61950b1fab7b153d396f78f117904de9bcfe90))
+* **mcp:** keep request data out of transport errors ([6ee61f9](https://github.com/openai/openai-agents-python/commit/6ee61f9afa66b4e2f40ad0bbd7e0022ebb74ff71))
+* **mcp:** omit transport exception details from initialization warnings ([#6333](https://github.com/openai/openai-agents-python/issues/6333)) ([6ee61f9](https://github.com/openai/openai-agents-python/commit/6ee61f9afa66b4e2f40ad0bbd7e0022ebb74ff71))
+* **mcp:** skip reconnecting a server when its cleanup fails ([#6397](https://github.com/openai/openai-agents-python/issues/6397)) ([2c98a7a](https://github.com/openai/openai-agents-python/commit/2c98a7a756b555cda601c986c1f00905b140f053))
+* **memory:** handle malformed encrypted session records ([#6329](https://github.com/openai/openai-agents-python/issues/6329)) ([b62fc86](https://github.com/openai/openai-agents-python/commit/b62fc86afc2ef1d96f1307cb685c5f2cea64dc86))
+* **memory:** preserve readable encrypted history on SQLite pop ([#6350](https://github.com/openai/openai-agents-python/issues/6350)) ([d5a7db6](https://github.com/openai/openai-agents-python/commit/d5a7db6e8aa9d8850c646633fcfaba17a102e5f8))
+* **models:** explain unexpected responses to non-streaming Chat Completions calls ([#6426](https://github.com/openai/openai-agents-python/issues/6426)) ([2f8a270](https://github.com/openai/openai-agents-python/commit/2f8a270dc9f580098a5eac33d0755655ef2467c4))
+* pair hosted file searches with tool replies in Chat Completions ([#6492](https://github.com/openai/openai-agents-python/issues/6492)) ([8131d3e](https://github.com/openai/openai-agents-python/commit/8131d3ea8e06d1b89f1f4b6a22ac42debd9f5776))
+* redact mixed provider payloads and handled tool failures in SDK logs ([#6605](https://github.com/openai/openai-agents-python/issues/6605)) ([d45cc9f](https://github.com/openai/openai-agents-python/commit/d45cc9f678d883a9b8989b2e333de7834ffeb480))
+* **sandbox:** anchor local snapshot hydration to the workspace ([83e8a87](https://github.com/openai/openai-agents-python/commit/83e8a87550be52649b5b024e29ae83c4687cb846))
+* **sandbox:** bound ZIP indexing by extractable member limits ([e272023](https://github.com/openai/openai-agents-python/commit/e272023f0953a9adb63085f1dde6c3d62eb966de))
+* **sandbox:** check declared skill availability without downloading files ([#6318](https://github.com/openai/openai-agents-python/issues/6318)) ([cd86644](https://github.com/openai/openai-agents-python/commit/cd86644cf35a83cc5078120ff17f8d63c922eb94))
+* **sandbox:** clean up the original Docker container and volumes ([#6338](https://github.com/openai/openai-agents-python/issues/6338)) ([b99ff4e](https://github.com/openai/openai-agents-python/commit/b99ff4e6e9170fbfe838c99c8b2ab9e84ee69f1d))
+* **sandbox:** enforce ZIP member limits while reading the directory index ([#6365](https://github.com/openai/openai-agents-python/issues/6365)) ([e272023](https://github.com/openai/openai-agents-python/commit/e272023f0953a9adb63085f1dde6c3d62eb966de))
+* **sandbox:** enter the workspace before starting background jobs ([#6447](https://github.com/openai/openai-agents-python/issues/6447)) ([1fe17da](https://github.com/openai/openai-agents-python/commit/1fe17dafefd1e72bc99410cb6171d1c6e4cb97e0))
+* **sandbox:** keep workspace symlinks working during snapshot restore ([#6330](https://github.com/openai/openai-agents-python/issues/6330)) ([83e8a87](https://github.com/openai/openai-agents-python/commit/83e8a87550be52649b5b024e29ae83c4687cb846))
+* **sandbox:** limit skill availability reads on E2B and Vercel ([#6378](https://github.com/openai/openai-agents-python/issues/6378)) ([9519a3d](https://github.com/openai/openai-agents-python/commit/9519a3d732502c55d09ae1fc4ae6b20ea7061826))
+* **sandbox:** preserve absolute commands in Unix local shell scripts ([#6448](https://github.com/openai/openai-agents-python/issues/6448)) ([78f9953](https://github.com/openai/openai-agents-python/commit/78f9953c66b8d1c1699b721e182d83d2bb9e6761))
+* **sandbox:** preserve Docker cleanup targets for live sessions ([b99ff4e](https://github.com/openai/openai-agents-python/commit/b99ff4e6e9170fbfe838c99c8b2ab9e84ee69f1d))
+* **sandbox:** require provisioned gcsfuse for Blaxel mounts ([#6327](https://github.com/openai/openai-agents-python/issues/6327)) ([8fa4019](https://github.com/openai/openai-agents-python/commit/8fa401963247861fedc42050c3f1d1798814f0c0))
+* **sandbox:** restore checksum-verified GCSFuse setup ([#6345](https://github.com/openai/openai-agents-python/issues/6345)) ([7d4a044](https://github.com/openai/openai-agents-python/commit/7d4a0445f8141bca867299f5857d14a62e5e7db6))
+* **sandbox:** wait for Docker named-pipe uploads to finish ([#6377](https://github.com/openai/openai-agents-python/issues/6377)) ([f760312](https://github.com/openai/openai-agents-python/commit/f7603124ff4e4d4f1628265082131293946df7ec))
+* **sessions:** skip JSON null rows when popping SQLite history ([#6449](https://github.com/openai/openai-agents-python/issues/6449)) ([f5b9a6e](https://github.com/openai/openai-agents-python/commit/f5b9a6e8a1efd5d8fe8f3407ac1bce84775ae158))
+* skip empty AnyLLM reasoning blocks ([#6482](https://github.com/openai/openai-agents-python/issues/6482)) ([892d4ae](https://github.com/openai/openai-agents-python/commit/892d4ae5a57f785f18c8ada1bfd930bdc0387a29))
+* **tools:** keep Unicode readable in structured tool input and output ([#6453](https://github.com/openai/openai-agents-python/issues/6453)) ([140ecf5](https://github.com/openai/openai-agents-python/commit/140ecf58461ba758174b5e6a14f9ee97cce843d4))
+* **tools:** reduce repeated encoding when escaping tool JSON ([#6574](https://github.com/openai/openai-agents-python/issues/6574)) ([df203fd](https://github.com/openai/openai-agents-python/commit/df203fde4370a7c8227559e9416583292e6b9cf6))
+* **tracing:** mark cancelled function spans ([#6451](https://github.com/openai/openai-agents-python/issues/6451)) ([56c0b77](https://github.com/openai/openai-agents-python/commit/56c0b77d5869912dd1c0d54b879d2a27b2bd3780))
+* wait for input guardrails in streamed runs and agent tools ([#6524](https://github.com/openai/openai-agents-python/issues/6524)) ([3803b78](https://github.com/openai/openai-agents-python/commit/3803b782ef9be56c9b1d68f42e340b0e8fbb3f7a))
 
 ## [0.26.2](https://github.com/openai/openai-agents-python/compare/v0.26.1...v0.26.2) (2026-12-01)
```

</details>
