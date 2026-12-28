# openai/openai-agents-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/openai/openai-agents-python/blob/a557a082dc845cc6ad26d85bcbde93a6c31004e0/CHANGELOG.md) |
| 来源版本 | `a557a082dc845cc6ad26d85bcbde93a6c31004e0` |
| 来源目录 Tree | `6ca20de1a25e367e65c517a917d23f6b902e2f2f` |
| 来源内容 Blob | `ffbdb320b0818044bb32ca0e99d456370142d908` |
| 摄取时间 | `2026-12-22T02:56:21.745819+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_openai_openai_agents_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `1b861206a76ff36cb058334c20f95de3972a04f7c24c5f35ea89571015ffea70` |
| 原文字节数 | `121808` |
| 原文行数 | `606` |

## 本次变化

- 新增行数 `61`.
- 删除行数 `0`.
- 完整 Diff 字节数 `12077`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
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
- Features
- Bug Fixes
- [0.23.1](https://github.com/openai/openai-agents-python/compare/v0.23.0...v0.23.1) (2026-10-02)

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/openai/openai-agents-python/blob/a557a082dc845cc6ad26d85bcbde93a6c31004e0/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ ffbdb320b0818044bb32ca0e99d456370142d908

@@ -1,4 +1,65 @@

 # Changelog
+
+## [0.29.0](https://github.com/openai/openai-agents-python/compare/v0.28.0...v0.29.0) (2026-12-21)
+
+
+### Features
+
+* add an optional A2A Agent executor ([#6670](https://github.com/openai/openai-agents-python/issues/6670)) ([838fd6d](https://github.com/openai/openai-agents-python/commit/838fd6d3b7f1c8b0b27c40284f9a816235376d15))
+* add camera-assisted clothing stock checks to the GPT-Live example ([c671013](https://github.com/openai/openai-agents-python/commit/c671013a51ed61c3ac7610aa0680d46f45ab6ff8))
+* add cooperative cancellation for non-streaming Runner tasks ([#6778](https://github.com/openai/openai-agents-python/issues/6778)) ([efd5a2d](https://github.com/openai/openai-agents-python/commit/efd5a2db80cca05c4f45d4bc4cc2ec17f5d2e536))
+* expose Agents SDK runs through an optional A2A executor ([838fd6d](https://github.com/openai/openai-agents-python/commit/838fd6d3b7f1c8b0b27c40284f9a816235376d15))
+
+
+### Bug Fixes
+
+* **a2a:** reject malformed agent card entries before RPC dispatch ([#6870](https://github.com/openai/openai-agents-python/issues/6870)) ([a3ebdf3](https://github.com/openai/openai-agents-python/commit/a3ebdf3d6f7da4dcf820565f082fc5ef7bf3faf1))
+* **a2a:** reject oversized continuations before remote reads ([#6879](https://github.com/openai/openai-agents-python/issues/6879)) ([29bbde2](https://github.com/openai/openai-agents-python/commit/29bbde2b9e2a60a94a78c06d48bca80796f6bfa8))
+* accept advertised argument names for strict tools with AliasPath ([#6823](https://github.com/openai/openai-agents-python/issues/6823)) ([2e66aa0](https://github.com/openai/openai-agents-python/commit/2e66aa013ca738e06b1cd4d4890a0511de687065))
+* **apply-diff:** preserve mixed line endings in file updates ([#6889](https://github.com/openai/openai-agents-python/issues/6889)) ([d89d342](https://github.com/openai/openai-agents-python/commit/d89d342c9e3b16733e5767d33ada1012cb044fd6))
+* **apply-diff:** reject ambiguous matches across repeated anchors ([#6861](https://github.com/openai/openai-agents-python/issues/6861)) ([938c7e4](https://github.com/openai/openai-agents-python/commit/938c7e4f1493b4f2ca40b8f563f4493672a4e82a))
+* **apply-diff:** reuse searches when checking for ambiguous edits ([#6907](https://github.com/openai/openai-agents-python/issues/6907)) ([6d49dda](https://github.com/openai/openai-agents-python/commit/6d49dda977db72e14eb47e0aebfd1e0436b09f1a))
+* block resume after an unconfirmed streamed input write ([#6894](https://github.com/openai/openai-agents-python/issues/6894)) ([b939078](https://github.com/openai/openai-agents-python/commit/b939078e317553e9a316ce3c1151a53efb17eadb))
+* **computer:** initialize each tool once per run context ([#6856](https://github.com/openai/openai-agents-python/issues/6856)) ([b07ee09](https://github.com/openai/openai-agents-python/commit/b07ee0930a2a070d1cc4935478d049fd556e3b44))
+* **computer:** isolate provider lifetimes across runs sharing a context ([#6899](https://github.com/openai/openai-agents-python/issues/6899)) ([9eb4e83](https://github.com/openai/openai-agents-python/commit/9eb4e8379f905d91c9e71cdba70f9412d36304f2))
+* **examples:** Reject mixed previews in the LangChain citations example ([#6878](https://github.com/openai/openai-agents-python/issues/6878)) ([fa8f0e0](https://github.com/openai/openai-agents-python/commit/fa8f0e0c1aac4dd8b14cecaa2cac22b3cfe26b95))
+* **examples:** return 400 for missing Twilio SIP webhook headers ([#6863](https://github.com/openai/openai-agents-python/issues/6863)) ([810edd4](https://github.com/openai/openai-agents-python/commit/810edd4bca8154a7f78985bd78826e2601ff55ef))
+* finish streamed teardown after cancellation ([#6831](https://github.com/openai/openai-agents-python/issues/6831)) ([88c051a](https://github.com/openai/openai-agents-python/commit/88c051acdf05b4d24bda4937641392a0e0f40602))
+* isolate hosted MCP retry metadata from unrelated exceptions ([#6896](https://github.com/openai/openai-agents-python/issues/6896)) ([ff91806](https://github.com/openai/openai-agents-python/commit/ff9180619e01a863a4a56646cb4d5a8b6558c729))
+* **mcp:** avoid hashing non-string required entries ([#6835](https://github.com/openai/openai-agents-python/issues/6835)) ([948fa82](https://github.com/openai/openai-agents-python/commit/948fa82c21757341a048fcd53fa34863490b0ada))
+* **mcp:** honor retry backoff for ambiguous tool errors ([#6842](https://github.com/openai/openai-agents-python/issues/6842)) ([dc50355](https://github.com/openai/openai-agents-python/commit/dc5035536fd64e1c4ee17f7faa31cf1ec02ea506))
+* **memory:** Keep AdvancedSQLiteSession compaction on the selected branch ([dd5cb12](https://github.com/openai/openai-agents-python/commit/dd5cb12d6ed466555b23a5ea15ae32c82649e9ec))
+* **memory:** keep AdvancedSQLiteSession compaction on the selected branch ([#6859](https://github.com/openai/openai-agents-python/issues/6859)) ([dd5cb12](https://github.com/openai/openai-agents-python/commit/dd5cb12d6ed466555b23a5ea15ae32c82649e9ec))
+* **memory:** restore computer screenshots in Conversations sessions ([#6865](https://github.com/openai/openai-agents-python/issues/6865)) ([fe618f2](https://github.com/openai/openai-agents-python/commit/fe618f2b9acf57d3428c5e78b69be18a32ceece2))
+* **models:** reject cancelled Responses before tool execution ([#6864](https://github.com/openai/openai-agents-python/issues/6864)) ([d88bdeb](https://github.com/openai/openai-agents-python/commit/d88bdeb6aaff29326ecc743c104199eaca17ed88))
+* omit hosted tool settings from Chat Completions errors ([#6871](https://github.com/openai/openai-agents-python/issues/6871)) ([d0e5514](https://github.com/openai/openai-agents-python/commit/d0e5514002205a30ace0827cf54e4a081c860855))
+* **openai:** correct saved prompt advice in Chat Completions ([#6858](https://github.com/openai/openai-agents-python/issues/6858)) ([0545203](https://github.com/openai/openai-agents-python/commit/0545203d4a93bfe35aa8c9ce7a2d8d35fad1c104))
+* **openai:** explain how to replace saved prompts ([0545203](https://github.com/openai/openai-agents-python/commit/0545203d4a93bfe35aa8c9ce7a2d8d35fad1c104))
+* preserve cache write counts by lifetime in usage totals ([#6900](https://github.com/openai/openai-agents-python/issues/6900)) ([d77e5fb](https://github.com/openai/openai-agents-python/commit/d77e5fb153e4faf6f8e2e695b96466b5deef8fca))
+* Preserve completed input guardrail results when a sibling raises ([d5d3b09](https://github.com/openai/openai-agents-python/commit/d5d3b09bbb81fd821cb3fc0811f7a1c1727a47d7))
+* preserve completed input guardrail results when a sibling raises ([#6828](https://github.com/openai/openai-agents-python/issues/6828)) ([d5d3b09](https://github.com/openai/openai-agents-python/commit/d5d3b09bbb81fd821cb3fc0811f7a1c1727a47d7))
+* Preserve optional MCP arguments during strict schema conversion ([d266a1c](https://github.com/openai/openai-agents-python/commit/d266a1c32fcdd213852079548fa6117c5901d00c))
+* preserve optional MCP arguments during strict schema conversion ([#6830](https://github.com/openai/openai-agents-python/issues/6830)) ([d266a1c](https://github.com/openai/openai-agents-python/commit/d266a1c32fcdd213852079548fa6117c5901d00c))
+* preserve shared input paths in strict function tools ([#6836](https://github.com/openai/openai-agents-python/issues/6836)) ([3907a0e](https://github.com/openai/openai-agents-python/commit/3907a0ebe7a7514f9ae33fd2931d443754560ca5))
+* **realtime:** keep tool dispatch aligned with successful agent updates ([#6873](https://github.com/openai/openai-agents-python/issues/6873)) ([94ccefd](https://github.com/openai/openai-agents-python/commit/94ccefd60d0ee215bee038a73184260cd43b6fdc))
+* **realtime:** prevent approved tool calls from starting after stream end ([#6868](https://github.com/openai/openai-agents-python/issues/6868)) ([85b6b38](https://github.com/openai/openai-agents-python/commit/85b6b38b8a535a5b4239bad428e851d3eff81279))
+* **realtime:** scope model overrides to a single connection ([#6866](https://github.com/openai/openai-agents-python/issues/6866)) ([569ed3c](https://github.com/openai/openai-agents-python/commit/569ed3cecda6096d45ca0dd8286467bbc6a194c9))
+* replay of delivered patch results and MCP approvals on resume ([#6862](https://github.com/openai/openai-agents-python/issues/6862)) ([730c3e9](https://github.com/openai/openai-agents-python/commit/730c3e9d2c5ac43bcaed9c5c6851e2cc0d3b8990))
+* Respect uv index configuration across development workflows ([3661d0a](https://github.com/openai/openai-agents-python/commit/3661d0a1d9e700e46e5e5083b385ed8ef304fce2))
+* respect uv index configuration across development workflows ([#6824](https://github.com/openai/openai-agents-python/issues/6824)) ([3661d0a](https://github.com/openai/openai-agents-python/commit/3661d0a1d9e700e46e5e5083b385ed8ef304fce2))
+* **run-state:** preserve native tool names when saving pending approvals ([#6888](https://github.com/openai/openai-agents-python/issues/6888)) ([0ceca6a](https://github.com/openai/openai-agents-python/commit/0ceca6ae4b90840676172672b66e429c31e7b060))
+* **sandbox:** Drain pending UnixLocal PTY launches during cleanup ([e7804c7](https://github.com/openai/openai-agents-python/commit/e7804c7f678235755f61bd47a3e01e05fec828cd))
+* **sandbox:** drain pending UnixLocal PTY launches during cleanup ([#6872](https://github.com/openai/openai-agents-python/issues/6872)) ([e7804c7](https://github.com/openai/openai-agents-python/commit/e7804c7f678235755f61bd47a3e01e05fec828cd))
+* **sandbox:** guard local sources when resuming Daytona sessions ([#6874](https://github.com/openai/openai-agents-python/issues/6874)) ([0d7c6be](https://github.com/openai/openai-agents-python/commit/0d7c6bedcd6191590488c9f461e4819456dfddd4))
+* **sandbox:** isolate directory listings from GNU TIME_STYLE ([#6893](https://github.com/openai/openai-agents-python/issues/6893)) ([4518195](https://github.com/openai/openai-agents-python/commit/4518195788e3b1ead1014201df99af9f78c960b2))
+* **sandbox:** isolate timed-out Docker shell commands ([#6882](https://github.com/openai/openai-agents-python/issues/6882)) ([6861fec](https://github.com/openai/openai-agents-python/commit/6861fec7b31b5ac91e1c1e3e90eb0ca5cf9adcdf))
+* **sandbox:** preserve filename whitespace in directory listings ([#6860](https://github.com/openai/openai-agents-python/issues/6860)) ([e02b373](https://github.com/openai/openai-agents-python/commit/e02b373b66787b0757ba80273f7750037d139c1a))
+* **schema:** preserve annotated root references in strict tool schemas ([#6857](https://github.com/openai/openai-agents-python/issues/6857)) ([1bfadc3](https://github.com/openai/openai-agents-python/commit/1bfadc3ba9ec11a5c2830dedf6e563b76b4ada3e))
+* Stop streamed output checks on input guardrail rejection ([b8b429e](https://github.com/openai/openai-agents-python/commit/b8b429e430d56c197226cf22c2b541f41e01981f))
+* stop streamed output checks on input guardrail rejection ([#6829](https://github.com/openai/openai-agents-python/issues/6829)) ([b8b429e](https://github.com/openai/openai-agents-python/commit/b8b429e430d56c197226cf22c2b541f41e01981f))
+* **streaming:** retain reported usage when a read fails after completion ([#6839](https://github.com/openai/openai-agents-python/issues/6839)) ([8e4f9c5](https://github.com/openai/openai-agents-python/commit/8e4f9c5542e32eef17f4cf7a2ac9e19eff3fd44c))
+* **tracing:** record function tool guardrail decisions ([#6880](https://github.com/openai/openai-agents-python/issues/6880)) ([548610a](https://github.com/openai/openai-agents-python/commit/548610a9ca3a7481fb145719759818eea0b8b70b))
+* **tracing:** respect positional-only timeouts during processor shutdown ([#6838](https://github.com/openai/openai-agents-python/issues/6838)) ([5c85702](https://github.com/openai/openai-agents-python/commit/5c85702e0d045bcc050ec2c155606524d2f663dc))
 
 ## [0.28.0](https://github.com/openai/openai-agents-python/compare/v0.27.0...v0.28.0) (2026-12-18)
```

</details>
