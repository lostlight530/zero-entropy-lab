# openai/openai-agents-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/CHANGELOG.md) |
| 来源版本 | `838fd6d3b7f1c8b0b27c40284f9a816235376d15` |
| 来源目录 Tree | `dc60e24735607967c0acf5d7f1518c3cf7ce2229` |
| 来源内容 Blob | `9a01f3d680b0ea29f7144d028b33d3d1357f36ce` |
| 摄取时间 | `2026-12-19T00:57:29.294717+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `d3ece51c506c84ea2b743fb61a8ee043ae6884eb42c30dd2b3b7b0b79a0d0648` |
| 原文字节数 | `109986` |
| 原文行数 | `545` |

## 本次变化

- 新增行数 `89`.
- 删除行数 `0`.
- 完整 Diff 字节数 `19000`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [0.28.0](https://github.com/openai/openai-agents-python/compare/v0.27.0...v0.28.0) (2026-12-18)
- Features
- Bug Fixes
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

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/openai/openai-agents-python/blob/838fd6d3b7f1c8b0b27c40284f9a816235376d15/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 9a01f3d680b0ea29f7144d028b33d3d1357f36ce

@@ -1,4 +1,93 @@

 # Changelog
+
+## [0.28.0](https://github.com/openai/openai-agents-python/compare/v0.27.0...v0.28.0) (2026-12-18)
+
+
+### Features
+
+* add an optional typed A2A client for Python agents ([#6725](https://github.com/openai/openai-agents-python/issues/6725)) ([80deee4](https://github.com/openai/openai-agents-python/commit/80deee41e4bd6c40b640707853f8197756b584bb))
+* add optional speech synthesis limits to VoicePipeline ([#6730](https://github.com/openai/openai-agents-python/issues/6730)) ([68164e6](https://github.com/openai/openai-agents-python/commit/68164e6bad52285508164e369646f37484fdf9ec))
+* identify model and guardrail failures in streamed runs ([#6727](https://github.com/openai/openai-agents-python/issues/6727)) ([28d9e74](https://github.com/openai/openai-agents-python/commit/28d9e749cb4e515aa566e3a273af2805318ab6e6))
+* let integrations inspect and remove trace processors ([#6688](https://github.com/openai/openai-agents-python/issues/6688)) ([f997fdc](https://github.com/openai/openai-agents-python/commit/f997fdc44f9a99b6c41d5b75ea59620100144c58))
+* **mcp:** add opt-in renewal for expired Streamable HTTP sessions ([#6658](https://github.com/openai/openai-agents-python/issues/6658)) ([ee04853](https://github.com/openai/openai-agents-python/commit/ee04853937bd969ad25e1139210708e16210287d))
+* **mcp:** support per-agent approval for local MCP tool calls ([#6660](https://github.com/openai/openai-agents-python/issues/6660)) ([fdbea73](https://github.com/openai/openai-agents-python/commit/fdbea736417c32765b7f1b2befbee27602206f15))
+
+
+### Bug Fixes
+
+* **a2a:** check request size before copying message fields ([#6784](https://github.com/openai/openai-agents-python/issues/6784)) ([793300c](https://github.com/openai/openai-agents-python/commit/793300c177c31fc597effbaece278954b1ad44ba))
+* **a2a:** reduce memory use when reading nested replies ([#6783](https://github.com/openai/openai-agents-python/issues/6783)) ([546bd5b](https://github.com/openai/openai-agents-python/commit/546bd5bdd838a10834889ca917113590640efc72))
+* **approvals:** recheck shell and patch tools when resuming a run ([#6692](https://github.com/openai/openai-agents-python/issues/6692)) ([f6a4ffb](https://github.com/openai/openai-agents-python/commit/f6a4ffba148ffb5383be51f3e37232db67352e0c))
+* avoid repeated traversal during nested approval lookup ([#6638](https://github.com/openai/openai-agents-python/issues/6638)) ([bb4ab60](https://github.com/openai/openai-agents-python/commit/bb4ab60ede81550084c471cc9e7eefe97d341d36))
+* **ci:** pin the Python release build dependencies ([#6646](https://github.com/openai/openai-agents-python/issues/6646)) ([e246900](https://github.com/openai/openai-agents-python/commit/e2469004f6e722659fe7c315eadd5d690efaa2e7))
+* Clean up sandbox sessions when memory storage is cancelled ([9d839c4](https://github.com/openai/openai-agents-python/commit/9d839c474599dfd4b2490a527f99c4126fe80bff))
+* clean up sandbox sessions when memory storage is cancelled ([#6771](https://github.com/openai/openai-agents-python/issues/6771)) ([9d839c4](https://github.com/openai/openai-agents-python/commit/9d839c474599dfd4b2490a527f99c4126fe80bff))
+* **codex:** keep host credentials out of explicit tool environments ([#6685](https://github.com/openai/openai-agents-python/issues/6685)) ([b3a6f39](https://github.com/openai/openai-agents-python/commit/b3a6f39247cf00cc2c8103513fe54deed0a98568))
+* continue runner cleanup after cancellation during teardown ([#6775](https://github.com/openai/openai-agents-python/issues/6775)) ([f7ac2ca](https://github.com/openai/openai-agents-python/commit/f7ac2cad8e334d781edc43ec7e1b7362093242f1))
+* **deps-dev:** bump twilio from 9.12.0 to 9.14.0 ([#6748](https://github.com/openai/openai-agents-python/issues/6748)) ([efab622](https://github.com/openai/openai-agents-python/commit/efab6229af12f9b55877f3dd401cef344ff0f417))
+* **deps:** bump asyncpg from 0.31.0 to 0.32.0 ([#6747](https://github.com/openai/openai-agents-python/issues/6747)) ([f01af20](https://github.com/openai/openai-agents-python/commit/f01af2097e23fd684387dc6543d2855c0a3a741a))
+* **deps:** bump bracex from 2.6 to 3.0 ([#6706](https://github.com/openai/openai-agents-python/issues/6706)) ([ce44159](https://github.com/openai/openai-agents-python/commit/ce441595dcb4cc814d4e35b9dcb9013870b13246))
+* **deps:** bump docker from 7.1.0 to 7.2.0 ([#6746](https://github.com/openai/openai-agents-python/issues/6746)) ([f60cab4](https://github.com/openai/openai-agents-python/commit/f60cab4c83e5b7b965725c51d5c4cc9ca070116c))
+* **deps:** bump pyjwt from 2.15.0 to 2.15.1 ([#6749](https://github.com/openai/openai-agents-python/issues/6749)) ([f76d015](https://github.com/openai/openai-agents-python/commit/f76d0159fef863491db7269a023c4f117535b7ff))
+* **deps:** update httpx2 requirement from &gt;=2.17.0 to &gt;=2.18.1 in /examples/realtime/twilio ([#6741](https://github.com/openai/openai-agents-python/issues/6741)) ([35fd99a](https://github.com/openai/openai-agents-python/commit/35fd99a4c75707460fb2f08b26d8aae5eca19ee4))
+* **deps:** update httpx2 requirement from &gt;=2.17.0 to &gt;=2.18.1 in /examples/realtime/twilio_sip ([#6744](https://github.com/openai/openai-agents-python/issues/6744)) ([bc2886d](https://github.com/openai/openai-agents-python/commit/bc2886d8e74713129d6bed85e8cc1d0bed1d3457))
+* **deps:** update httpx2 requirement in /examples/realtime/twilio ([35fd99a](https://github.com/openai/openai-agents-python/commit/35fd99a4c75707460fb2f08b26d8aae5eca19ee4))
+* **deps:** update httpx2 requirement in /examples/realtime/twilio_sip ([bc2886d](https://github.com/openai/openai-agents-python/commit/bc2886d8e74713129d6bed85e8cc1d0bed1d3457))
+* **deps:** update LiteLLM, filelock, and dnspython in uv.lock ([#6811](https://github.com/openai/openai-agents-python/issues/6811)) ([ff21927](https://github.com/openai/openai-agents-python/commit/ff21927964dd7a31deb49ed57b91f5914e234a70))
+* **deps:** update openai requirement from &lt;4,&gt;=3.61.0 to &gt;=3.66.0,&lt;4 in /examples/realtime/twilio_sip ([#6743](https://github.com/openai/openai-agents-python/issues/6743)) ([2de7adb](https://github.com/openai/openai-agents-python/commit/2de7adb5f3a54e1d9a456195a0c24b69f1854e71))
+* **deps:** update openai requirement in /examples/realtime/twilio_sip ([2de7adb](https://github.com/openai/openai-agents-python/commit/2de7adb5f3a54e1d9a456195a0c24b69f1854e71))
+* **deps:** update twilio requirement from &lt;10,&gt;=9.13.0 to &gt;=9.14.0,&lt;10 in /examples/realtime/twilio ([#6742](https://github.com/openai/openai-agents-python/issues/6742)) ([2bc6182](https://github.com/openai/openai-agents-python/commit/2bc618252afcc1b309ab9c6cd0247ac78bd5742e))
+* **deps:** update twilio requirement in /examples/realtime/twilio ([2bc6182](https://github.com/openai/openai-agents-python/commit/2bc618252afcc1b309ab9c6cd0247ac78bd5742e))
+* **deps:** update uvicorn requirement from &gt;=0.55.0 to &gt;=0.56.0 in /examples/realtime/twilio_sip ([#6745](https://github.com/openai/openai-agents-python/issues/6745)) ([ca65dd3](https://github.com/openai/openai-agents-python/commit/ca65dd30476e9bdbc26aa652906254e6f6a8089d))
+* **deps:** update uvicorn requirement in /examples/realtime/twilio_sip ([ca65dd3](https://github.com/openai/openai-agents-python/commit/ca65dd30476e9bdbc26aa652906254e6f6a8089d))
+* **docs:** bound page reads in the translation model check ([#6782](https://github.com/openai/openai-agents-python/issues/6782)) ([c1ca18d](https://github.com/openai/openai-agents-python/commit/c1ca18dfef48127241bc51cc1ee0650ff9a0fcb0))
+* **docs:** check each translation for stale model references ([#6767](https://github.com/openai/openai-agents-python/issues/6767)) ([a042171](https://github.com/openai/openai-agents-python/commit/a042171daa76434095d8f83a86c7342d73ebbb19))
+* **docs:** Publish guides with their examples and explain visible chat ([#6734](https://github.com/openai/openai-agents-python/issues/6734)) ([1dfc27d](https://github.com/openai/openai-agents-python/commit/1dfc27dc6118235210f6bf14192258310d3d7e98))
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
