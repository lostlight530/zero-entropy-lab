# google/adk-python · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [google/adk-python](https://github.com/google/adk-python) |
| 来源文件 | [CHANGELOG.md](https://github.com/google/adk-python/blob/feedbdb519e79df2cb360684c1f60dcea4777db2/CHANGELOG.md) |
| 来源版本 | `feedbdb519e79df2cb360684c1f60dcea4777db2` |
| 来源目录 Tree | `cc948d0b507f277195e944cd9d4fcfa2e52526d8` |
| 来源内容 Blob | `b2d580dbfd1666a8302812441dd2df52b28db4ec` |
| 摄取时间 | `2026-12-18T01:03:56.419464+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_google_adk_python_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `2046293b29a8ff3e5c59204fb0cf92217b1f4f3788ee2edc330c70bed049ef5a` |
| 原文字节数 | `692828` |
| 原文行数 | `5255` |

## 本次变化

- 新增行数 `189`.
- 删除行数 `0`.
- 完整 Diff 字节数 `32681`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [2.17.1](https://github.com/google/adk-python/compare/v2.17.0...v2.17.1) (2026-12-17)
- Highlights
- [2.17.0](https://github.com/google/adk-python/compare/v2.16.1...v2.17.0) (2026-12-15)
- Highlights
- Security hardening
- Behavior changes
- Deprecations and dependency updates
- Features
- Bug Fixes
- Performance Improvements
- Documentation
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

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/google/adk-python/blob/feedbdb519e79df2cb360684c1f60dcea4777db2/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ b2d580dbfd1666a8302812441dd2df52b28db4ec

@@ -1,4 +1,193 @@

 # Changelog
+
+## [2.17.1](https://github.com/google/adk-python/compare/v2.17.0...v2.17.1) (2026-12-17)
+
+### Highlights
+
+This release improves model observability and compatibility by propagating session IDs to LiteLLM proxies and expanding support for unversioned Gemini model names.
+
+* **Models**: Track session context downstream by automatically forwarding ADK session IDs to LiteLLM proxies. ([012496b](https://github.com/google/adk-python/commit/012496b0208d135275a7fa647fd5870446acd1e4))
+* **Models**: Use unversioned Gemini model names directly without encountering model resolution issues. ([8921b94](https://github.com/google/adk-python/commit/8921b94f3379ceb381d886298c5d42042a4172f2))
+
+## [2.17.0](https://github.com/google/adk-python/compare/v2.16.1...v2.17.0) (2026-12-15)
+
+### Highlights
+
+This release expands classifier capabilities with multi-question routing and Vertex AI Decisions API support, adds full `App` export to `to_mcp_server`, enables live session context updates without reconnecting, introduces `FsspecArtifactService` signed URLs and `BaseEnvironment.release()`, hardens A2A file URI handling and OAuth2 resume validation, and cuts multi-agent late-turn overhead.
+
+* **`ClassifierNode` and `GeminiDecisionsClassifier`**: Batch multiple classification questions (including dynamic questions and custom routing) into a single `ClassifierNode` call, authenticate `GeminiDecisionsClassifier` against the Vertex AI Decisions API with IAM/ADC (`vertexai=True`), and default both backends to `gemini-decision-2`. See the [ClassifierNode unit guide](https://github.com/google/adk-python/blob/main/docs/guides/labs/classifiers/classifier_node/index.md) and [GeminiDecisionsClassifier unit guide](https://github.com/google/adk-python/blob/main/docs/guides/labs/classifiers/gemini_decisions_classifier/index.md) for more details. ([2b46f66](https://github.com/google/adk-python/commit/2b46f6625aefdc51e57531f1770572ea1f8e9c5b), [72988bf](https://github.com/google/adk-python/commit/72988bf4bbe697fc39cc78874169ae08ce1385bc), [56beb33](https://github.com/google/adk-python/commit/56beb33bbe437059b599f09a643c4af4e08825c9))
+* **`to_mcp_server` and `McpToolset`**: Export full ADK `App` instances directly as Model Context Protocol (MCP) servers (see the [agent-to-MCP unit guide](https://github.com/google/adk-python/blob/main/docs/guides/tools/mcp_tool/agent_to_mcp/index.md) for more details), and control oversized MCP output schemas on `McpTool`, `McpToolset`, and `McpToolsetConfig` with `include_output_schema` (see the [MCP toolset unit guide](https://github.com/google/adk-python/blob/main/docs/guides/tools/mcp_tool/mcp_toolset/index.md) for more details). ([2255add](https://github.com/google/adk-python/commit/2255add20b7625e53e80cff4e4f9806ce2e37c30), [cecb9de](https://github.com/google/adk-python/commit/cecb9de858177ab4ad3028dc781bb35993b7ea5a))
+* **Live context updates (`RunConfig.enable_live_context_updates`)**: Automatically rebuild and push updated system instructions and tools to active Gemini Live sessions when session state changes or a turn ends, without reconnecting (enabled by default; set `enable_live_context_updates=False` to opt out). See the [unit guide](https://github.com/google/adk-python/blob/main/docs/guides/live/context_updates/index.md) for more details. ([11def2b](https://github.com/google/adk-python/commit/11def2b3aa905ca97fb96d6a95f2c9324ee95a4f))
+* **`FsspecArtifactService` URLs and `BaseEnvironment.release()`**: Generate authenticated and signed URLs (`get_authenticated_url`, `get_signed_url`) in `FsspecArtifactService`, and explicitly destroy session- or user-scoped environment resources with `BaseEnvironment.release()`. See the [BaseEnvironment unit guide](https://github.com/google/adk-python/blob/main/docs/guides/environment/base_environment/index.md) for more details. ([444893e](https://github.com/google/adk-python/commit/444893ebc738dd652704060fb66a058c336b5611), [d7a9a0a](https://github.com/google/adk-python/commit/d7a9a0a39b15ec56718ea96c9c3fdf950c926c95))
+* **A2A `FileUriPolicy`, optimization, and performance**: Control which A2A file URIs reach the model with `FileUriPolicy` (see the [unit guide](https://github.com/google/adk-python/blob/main/docs/guides/a2a/converters/file_uri_policy/index.md) for more details), opt into successive-halving sweeps in `GridSearchAgentOptimizer`, allow OpenAI SDK 3.x, and cut late-turn multi-agent overhead by 9-16%. ([cd370b4](https://github.com/google/adk-python/commit/cd370b4d6071ca27b52a2a292bef02e02a843701), [c6e23e1](https://github.com/google/adk-python/commit/c6e23e1e79444b4d6958646dc655c6af5ad2104c), [a6ece03](https://github.com/google/adk-python/commit/a6ece03cbe93eb4a41f3cb080ed64283096660be), [95661be](https://github.com/google/adk-python/commit/95661be7fb556d34f2ced86f0dd93928b1c6dac9), [2d7f265](https://github.com/google/adk-python/commit/2d7f2651459cb34d82e454fe151144ff7e96defb))
+
+#### Security hardening
+
+* **OAuth2 state validation on `LlmAgent` resume**: To prevent OAuth login CSRF (where a callback with another user's code and state could bind attacker credentials to a session), custom `LlmAgent` callers returning a direct `access_token` for an ADK-generated OAuth2 request must echo `oauth2.state` from `adk_request_credential`, and callers returning a bare `auth_code` without `auth_response_uri` must forward `oauth2.state` from the OAuth redirect callback alongside the code. ([70ea649](https://github.com/google/adk-python/commit/70ea6496bd5b061181668b1b015bb973410c6f89))
+* **A2A `FileUriPolicy` denies file URIs by default**: To prevent untrusted A2A callers from directing the model to fetch arbitrary caller-chosen file URIs, A2A file URIs now become a text placeholder by default (and file URIs nested in `FunctionResponse.parts` are stripped); set `file_uri_policy` on `A2aAgentExecutorConfig` or `A2aRemoteAgentConfig` with `FileUriPolicy.allow_prefixes(...)` or `FileUriPolicy.allow_all()` to opt in. ([c6e23e1](https://github.com/google/adk-python/commit/c6e23e1e79444b4d6958646dc655c6af5ad2104c), [cd370b4](https://github.com/google/adk-python/commit/cd370b4d6071ca27b52a2a292bef02e02a843701))
+* **`AgentEngineSandboxCodeExecutor` stores sandbox bindings in process**: To prevent callers from modifying session state to redirect code execution into another sandbox accessible to the server, sandbox bindings are now held in per-instance memory instead of `session.state['sandbox_name']`, so pre-seeded `session.state['sandbox_name']` is ignored and auto-created sandboxes are no longer shared across processes or replicas; configure `sandbox_resource_name` explicitly to share a sandbox across replicas. ([80e438b](https://github.com/google/adk-python/commit/80e438b638319959a295c2a0c23238a1aaab6c44))
+* **`ModelArmorPlugin` buffers SSE chunks until output screening**: To prevent unscreened text or grounding metadata from reaching callers before output screening completes, partial SSE chunks are held back when output screening is configured and only the aggregated final response is screened and emitted. ([89a764e](https://github.com/google/adk-python/commit/89a764e1b2e842299580245cec494dae79abf1e0))
+
+#### Behavior changes
+
+* **`GeminiDecisionsClassifier` defaults to `gemini-decision-2`**: Both the Gemini Developer API and Vertex AI (`global`, `us`, and `eu`) now default to `gemini-decision-2` instead of `gemini-decision-1` and `gemini-decision-exp`; callers who tuned thresholds against `gemini-decision-1` can pass `model="gemini-decision-1"` or recalibrate for `gemini-decision-2`. ([56beb33](https://github.com/google/adk-python/commit/56beb33bbe437059b599f09a643c4af4e08825c9))
+
+#### Deprecations and dependency updates
+
+* **`FsspecArtifactService` requires `gcsfs >= 2026.12.0` for GCS saves (`@experimental`)**: Saving to `gs://` with an older `gcsfs` now raises `ImportError`; upgrade `gcsfs` to `2026.12.0` or newer. ([e3231dc](https://github.com/google/adk-python/commit/e3231dc5e5850d992377f55bce67b79481c67f07))
... [DIFF_PREVIEW_TRUNCATED]
```

</details>
