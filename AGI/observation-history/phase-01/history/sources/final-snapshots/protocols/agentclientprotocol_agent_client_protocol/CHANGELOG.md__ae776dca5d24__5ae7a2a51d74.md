# agentclientprotocol/agent-client-protocol · CHANGELOG.md

> 当前有效引用快照. 完整原文由固定 Git Blob 保存, 当前活动输入不重复内联.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [agentclientprotocol/agent-client-protocol](https://github.com/agentclientprotocol/agent-client-protocol) |
| 来源文件 | [CHANGELOG.md](https://github.com/agentclientprotocol/agent-client-protocol/blob/5ae7a2a51d74f0856c2d4264db21bd23ef3c93fd/CHANGELOG.md) |
| 来源版本 | `5ae7a2a51d74f0856c2d4264db21bd23ef3c93fd` |
| 来源目录 Tree | `deeb9ed5755fa20c790fc75be1d204313798a307` |
| 来源内容 Blob | `ae776dca5d24424484594bbe4d6ec88b8453f5f6` |
| 摄取时间 | `2026-12-23T01:51:11.348087+00:00` |
| 归属层 | `protocols` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_agentclientprotocol_agent_client_protocol_changelog_md` |
| 快照模式 | `PINNED_EXTERNAL_REFERENCE` |
| 规范内容 SHA256 | `23c35e79d428e00e5b4df0db8b4d63711334fe0cadae948bf8a3aba3b6dd0ff3` |
| 原文字节数 | `73476` |
| 原文行数 | `1130` |

## 本次变化

- 新增行数 `17`.
- 删除行数 `0`.
- 完整 Diff 字节数 `2015`.
- 来源变化不等于本仓执行验证或独立研究次数.

## 阅读导航

- Changelog
- [Unreleased]
- [1.26.1](https://github.com/agentclientprotocol/agent-client-protocol/compare/v1.26.0...v1.26.1) - 2026-12-22
- Other
- [1.26.0](https://github.com/agentclientprotocol/agent-client-protocol/compare/v1.25.0...v1.26.0) - 2026-12-16
- Added
- Fixed
- Other
- [1.25.0](https://github.com/agentclientprotocol/agent-client-protocol/compare/v1.24.0...v1.25.0) - 2026-12-11
- Added
- Other
- [1.24.0](https://github.com/agentclientprotocol/agent-client-protocol/compare/v1.23.1...v1.24.0) - 2026-12-09
- Added
- Fixed
- Other
- [1.23.1](https://github.com/agentclientprotocol/agent-client-protocol/compare/v1.23.0...v1.23.1) - 2026-12-07
- Other
- [1.23.0](https://github.com/agentclientprotocol/agent-client-protocol/compare/v1.22.0...v1.23.0) - 2026-12-07
- Added
- Other
- [1.22.0](https://github.com/agentclientprotocol/agent-client-protocol/compare/v1.21.2...v1.22.0) - 2026-11-23
- Added
- Fixed
- Other

## 原文完整性与取回

- [按固定源提交读取完整原文](https://github.com/agentclientprotocol/agent-client-protocol/blob/5ae7a2a51d74f0856c2d4264db21bd23ef3c93fd/CHANGELOG.md).
- 原文由来源 Blob SHA 与规范内容 SHA256 共同识别.
- 被替换的完整活动快照先原样封存到只追加 Archive.
- Diff 过长时只展示有界预览, 预览不代表完整差异.

<details>
<summary>展开有界版本差异</summary>

```diff
--- previous

+++ ae776dca5d24424484594bbe4d6ec88b8453f5f6

@@ -1,6 +1,23 @@

 # Changelog
 
 ## [Unreleased]
+
+## [1.26.1](https://github.com/agentclientprotocol/agent-client-protocol/compare/v1.26.0...v1.26.1) - 2026-12-22
+
+### Other
+
+- clarify v2 request validation and error responses ([#3176](https://github.com/agentclientprotocol/agent-client-protocol/pull/3176))
+- clarify how tool calls reference unavailable sessions during replay ([#3175](https://github.com/agentclientprotocol/agent-client-protocol/pull/3175))
+- clarify which snapshot to use for auth and quota updates ([#3174](https://github.com/agentclientprotocol/agent-client-protocol/pull/3174))
+- clarify how session/fork works without a cursor ([#3173](https://github.com/agentclientprotocol/agent-client-protocol/pull/3173))
+- clarify when to remove items from the background list ([#3172](https://github.com/agentclientprotocol/agent-client-protocol/pull/3172))
+- clarify session/set_title errors for missing sessions ([#3171](https://github.com/agentclientprotocol/agent-client-protocol/pull/3171))
+- clarify history and cursor rules for session/fork ([#3168](https://github.com/agentclientprotocol/agent-client-protocol/pull/3168))
+- clarify querying options and forking inactive sessions ([#3166](https://github.com/agentclientprotocol/agent-client-protocol/pull/3166))
+- clarify renaming inactive sessions ([#3165](https://github.com/agentclientprotocol/agent-client-protocol/pull/3165))
+- clarify config changes during foreground work in ACP v2 ([#3164](https://github.com/agentclientprotocol/agent-client-protocol/pull/3164))
+- clarify replay ordering and live updates in ACP v2 ([#3155](https://github.com/agentclientprotocol/agent-client-protocol/pull/3155))
+- clarify validation of initial session config options in v2 ([#3152](https://github.com/agentclientprotocol/agent-client-protocol/pull/3152))
 
 ## [1.26.0](https://github.com/agentclientprotocol/agent-client-protocol/compare/v1.25.0...v1.26.0) - 2026-12-16
```

</details>
