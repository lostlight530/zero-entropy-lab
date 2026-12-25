# openai/openai-agents-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/openai/openai-agents-python/blob/0cedc81482a9243cc1ba78969a80a49930415419/CHANGELOG.md) |
| 来源版本 | `0cedc81482a9243cc1ba78969a80a49930415419` |
| 来源目录 Tree | `d3e0f978d8e5be1b78e81028cf8002c9361a37c6` |
| 来源内容 Blob | `32298766cdd4ba11fcd90e682c1b49e98f8b0050` |
| 摄取时间 | `2026-12-25T01:58:14.832183+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `2c74f9c76dc2d5a55f29ccd4b6d2fe50aa4ecc3140d743c1f6af2e520dce9596` |
| 原文字节数 | `132849` |
| 原文行数 | `662` |

## 本次变化

- 新增行数 `56`.
- 删除行数 `0`.
- 完整 Diff 字节数 `11291`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [0.30.0](https://github.com/openai/openai-agents-python/compare/v0.29.0...v0.30.0) (2026-12-24)
- Features
- Bug Fixes
- [0.29.0](https://github.com/openai/openai-agents-python/compare/v0.28.0...v0.29.0) (2026-12-21)
- Features
- Bug Fixes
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

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/openai/openai-agents-python/blob/0cedc81482a9243cc1ba78969a80a49930415419/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ 32298766cdd4ba11fcd90e682c1b49e98f8b0050

@@ -1,4 +1,60 @@

 # Changelog
+
+## [0.30.0](https://github.com/openai/openai-agents-python/compare/v0.29.0...v0.30.0) (2026-12-24)
+
+
+### Features
+
+* configure the input format for initial guardrails ([#6951](https://github.com/openai/openai-agents-python/issues/6951)) ([f16f532](https://github.com/openai/openai-agents-python/commit/f16f5328aadb459f1fd03df1be0de27b519a5277))
+
+
+### Bug Fixes
+
+* allow input before a pending handoff on resume ([#6957](https://github.com/openai/openai-agents-python/issues/6957)) ([c5b16f3](https://github.com/openai/openai-agents-python/commit/c5b16f32671d30d17570e6c6e5c1578ed41dbb77))
+* allow RunState.add_input before a pending handoff ([#6962](https://github.com/openai/openai-agents-python/issues/6962)) ([f8bbbe9](https://github.com/openai/openai-agents-python/commit/f8bbbe995099c9ec0f2238d48a6053f3758345f2))
+* avoid repeated output scans when restoring legacy RunState checkpoints ([#6917](https://github.com/openai/openai-agents-python/issues/6917)) ([e027576](https://github.com/openai/openai-agents-python/commit/e027576fac17a1e51113e70948dc03eed2d83309))
+* compact only session history retained after appends ([#6984](https://github.com/openai/openai-agents-python/issues/6984)) ([74e6551](https://github.com/openai/openai-agents-python/commit/74e6551db5c1575f403327e94558f47721b8ccb9))
+* **deps-dev:** bump coverage from 7.16.1 to 7.16.2 ([#6942](https://github.com/openai/openai-agents-python/issues/6942)) ([126c124](https://github.com/openai/openai-agents-python/commit/126c12448f9828b3ff4ab2f066b85aebfa843af2))
+* **deps:** bump mcp from 1.30.0 to 2.3.0 ([#6940](https://github.com/openai/openai-agents-python/issues/6940)) ([1cd0500](https://github.com/openai/openai-agents-python/commit/1cd0500a2e50b9d667f54024d2a600fcfa83d651))
+* **deps:** bump pydantic from 2.14.3 to 2.14.4 ([#6939](https://github.com/openai/openai-agents-python/issues/6939)) ([90d000e](https://github.com/openai/openai-agents-python/commit/90d000e7282d5f735c7b9221eccdd4e8a6922ad6))
+* **deps:** bump python-multipart from 0.0.31 to 0.0.32 ([#6938](https://github.com/openai/openai-agents-python/issues/6938)) ([b5e333c](https://github.com/openai/openai-agents-python/commit/b5e333c537b57609412665a599525c92e379b157))
+* **deps:** update fastapi requirement from &gt;=0.165.0 to &gt;=0.168.1 in /examples/realtime/twilio_sip ([#6935](https://github.com/openai/openai-agents-python/issues/6935)) ([9bf2cae](https://github.com/openai/openai-agents-python/commit/9bf2cae45ed4fecf577b86740f5dcd13d1cd21ce))
+* **deps:** update fastapi requirement in /examples/realtime/twilio_sip ([9bf2cae](https://github.com/openai/openai-agents-python/commit/9bf2cae45ed4fecf577b86740f5dcd13d1cd21ce))
+* **deps:** update locked Daytona clients to 0.240.0 ([#6941](https://github.com/openai/openai-agents-python/issues/6941)) ([14970b2](https://github.com/openai/openai-agents-python/commit/14970b205abd4c1871aa3cee77fc1fe2c87293a9))
+* **deps:** update openai requirement from &lt;4,&gt;=3.66.0 to &gt;=3.69.1,&lt;4 in /examples/realtime/twilio_sip ([#6936](https://github.com/openai/openai-agents-python/issues/6936)) ([d8e8e59](https://github.com/openai/openai-agents-python/commit/d8e8e59b3d997904e5510af2f52d5eab2bbe06a1))
+* **deps:** update openai requirement in /examples/realtime/twilio_sip ([d8e8e59](https://github.com/openai/openai-agents-python/commit/d8e8e59b3d997904e5510af2f52d5eab2bbe06a1))
+* **deps:** update uvicorn requirement from &gt;=0.56.0 to &gt;=0.57.0 in /examples/realtime/twilio_sip ([#6937](https://github.com/openai/openai-agents-python/issues/6937)) ([6228b6a](https://github.com/openai/openai-agents-python/commit/6228b6a9ac6e7fbdcb2a312ba6c0d091ef6a3dbf))
+* **deps:** update uvicorn requirement in /examples/realtime/twilio_sip ([6228b6a](https://github.com/openai/openai-agents-python/commit/6228b6a9ac6e7fbdcb2a312ba6c0d091ef6a3dbf))
+* derive missing token totals in Chat Completions ([#6952](https://github.com/openai/openai-agents-python/issues/6952)) ([502c000](https://github.com/openai/openai-agents-python/commit/502c000a42e2e1f6a7a05e9ccca6726b4d0ae703))
+* **examples:** Escape terminal controls in LangChain citation output ([#6916](https://github.com/openai/openai-agents-python/issues/6916)) ([9dc181e](https://github.com/openai/openai-agents-python/commit/9dc181e4855a4aed7dc5ac6f578251c134e55561))
+* finish computer disposal on immediate stream cancellation ([#6923](https://github.com/openai/openai-agents-python/issues/6923)) ([a557a08](https://github.com/openai/openai-agents-python/commit/a557a082dc845cc6ad26d85bcbde93a6c31004e0))
+* **handoffs:** honor input filters after tool approval ([#6883](https://github.com/openai/openai-agents-python/issues/6883)) ([e9334da](https://github.com/openai/openai-agents-python/commit/e9334da0585f1d51eedf10ef8ff85818240ff335))
+* invalidate stale compaction response IDs after session appends ([#6980](https://github.com/openai/openai-agents-python/issues/6980)) ([153909f](https://github.com/openai/openai-agents-python/commit/153909fce7cdf59db564a0480a775adad0daac61))
+* keep UnixLocal PTY writes from blocking the event loop ([#6983](https://github.com/openai/openai-agents-python/issues/6983)) ([a7c0bc6](https://github.com/openai/openai-agents-python/commit/a7c0bc668a4f54790c496aaaaa8fed00812fd43e))
+* mark hosted MCP WebSocket send and receive timeouts as replay-unsafe ([#6973](https://github.com/openai/openai-agents-python/issues/6973)) ([7d83914](https://github.com/openai/openai-agents-python/commit/7d83914c93415ae23097e6e7dcdb582e3055dcff))
+* preserve compaction rollback history when sessions clear items in place ([#6945](https://github.com/openai/openai-agents-python/issues/6945)) ([e17cff1](https://github.com/openai/openai-agents-python/commit/e17cff1b669da4351f7e9a384c5b2a972a3d9a4a))
+* preserve compressed stream errors in sandbox writes ([#6914](https://github.com/openai/openai-agents-python/issues/6914)) ([1588886](https://github.com/openai/openai-agents-python/commit/1588886688a354c870ff97f3f113fb731d112f38))
+* preserve computer screenshots when filtering model input ([#6919](https://github.com/openai/openai-agents-python/issues/6919)) ([0812e9e](https://github.com/openai/openai-agents-python/commit/0812e9e3fe29e153d9df6ada1aab2d352656b98f))
+* preserve encrypted session history when pop authentication fails ([#6996](https://github.com/openai/openai-agents-python/issues/6996)) ([9143a2b](https://github.com/openai/openai-agents-python/commit/9143a2b14e97d3b1aca7965f51080f7d6eda08fb))
+* preserve execute bits for scripts copied by LocalDir ([#6978](https://github.com/openai/openai-agents-python/issues/6978)) ([3c5389f](https://github.com/openai/openai-agents-python/commit/3c5389f6b8a0e230aee19057358ab4b251133c25))
+* preserve recursive references in singleton allOf schemas ([#6913](https://github.com/openai/openai-agents-python/issues/6913)) ([24ab80c](https://github.com/openai/openai-agents-python/commit/24ab80cc74398f2f926a2ed2aef959723506c1cc))
+* preserve sandbox snapshots when workspace startup fails ([#6969](https://github.com/openai/openai-agents-python/issues/6969)) ([7a9ba33](https://github.com/openai/openai-agents-python/commit/7a9ba33ad30c11ba9998943144c4f44e22a18c22))
+* preserve unreadable encrypted messages during compaction ([#6989](https://github.com/openai/openai-agents-python/issues/6989)) ([8e0a485](https://github.com/openai/openai-agents-python/commit/8e0a4852795d3a58c329401a135e2698a2384ff5))
+* prune orphan calls from normalized handoff replay ([#6950](https://github.com/openai/openai-agents-python/issues/6950)) ([d518626](https://github.com/openai/openai-agents-python/commit/d518626445100047f77616743c2a4943ec6ab3d7))
+* record callback failures on function tool guardrail spans ([#6920](https://github.com/openai/openai-agents-python/issues/6920)) ([288b911](https://github.com/openai/openai-agents-python/commit/288b911dbb99608dfb0302debd4903ba67eacb2b))
+* record callback failures on function tool guardrail spans ([#6924](https://github.com/openai/openai-agents-python/issues/6924)) ([83a2710](https://github.com/openai/openai-agents-python/commit/83a271084d1e378457d7ed92ec492675855bc55c))
+* recover pending approvals after a resumed Session write fails ([#6976](https://github.com/openai/openai-agents-python/issues/6976)) ([31c54b0](https://github.com/openai/openai-agents-python/commit/31c54b0dc8afef5a6a90bcfec355db5f551adbff))
+* recover tool results after end hooks fail with deferred input ([#6982](https://github.com/openai/openai-agents-python/issues/6982)) ([a6f2473](https://github.com/openai/openai-agents-python/commit/a6f2473d2ba5a9dc262de76dda52608d6c401221))
+* reduce host memory use for small edits in apply_diff ([#6944](https://github.com/openai/openai-agents-python/issues/6944)) ([6f37546](https://github.com/openai/openai-agents-python/commit/6f37546b009ece01ee6b82b4718d64c5eee2c924))
+* respect Redis client encoding when reading and popping session history ([#7006](https://github.com/openai/openai-agents-python/issues/7006)) ([8f1db06](https://github.com/openai/openai-agents-python/commit/8f1db06eb22b21241bdb89de847eb65f8a8b7131))
+* **sandbox:** preserve TLS while draining Docker uploads ([#6912](https://github.com/openai/openai-agents-python/issues/6912)) ([e6211bd](https://github.com/openai/openai-agents-python/commit/e6211bde6ce7ea7df75f8804e3d075c6f556df07))
+* **sandbox:** protect mounted storage during snapshots, resume and cleanupThis ([#6897](https://github.com/openai/openai-agents-python/issues/6897)) ([e215973](https://github.com/openai/openai-agents-python/commit/e2159730a8ae2a4f8cd023c7659265d7559672f5))
+* **sandbox:** render configured paths for nested mounts ([#6908](https://github.com/openai/openai-agents-python/issues/6908)) ([4486360](https://github.com/openai/openai-agents-python/commit/448636098988a22b63223b11909b60840a4bca19))
+* skip non-UTF-8 SKILL.md files during lazy skill discovery ([#7000](https://github.com/openai/openai-agents-python/issues/7000)) ([fbaadd4](https://github.com/openai/openai-agents-python/commit/fbaadd4e766887a4106bb12c94b791ff09e2fdb8))
+* trace the reported model on truncated Chat Completions streams ([#6997](https://github.com/openai/openai-agents-python/issues/6997)) ([a32bd73](https://github.com/openai/openai-agents-python/commit/a32bd73edf4bc7e289230ec513636d0407434285))
+* treat Modal PTY stream EOF as normal reader completion ([#6910](https://github.com/openai/openai-agents-python/issues/6910)) ([288829b](https://github.com/openai/openai-agents-python/commit/288829bd4fe868aa6b84686c0e2616426130e75f))
+* unlink UnixLocal workspace symlinks without deleting their targets ([#6915](https://github.com/openai/openai-agents-python/issues/6915)) ([657a530](https://github.com/openai/openai-agents-python/commit/657a530d63596d5ad02187009b6eff6365ac87ff))
+* **voice:** Close failed speech groups before the pipeline trace ends ([#6967](https://github.com/openai/openai-agents-python/issues/6967)) ([07e8b8f](https://github.com/openai/openai-agents-python/commit/07e8b8fce6ef23f232d0fd04cc4ce22b0ef7e4f4))
 
 ## [0.29.0](https://github.com/openai/openai-agents-python/compare/v0.28.0...v0.29.0) (2026-12-21)
```

</details>
