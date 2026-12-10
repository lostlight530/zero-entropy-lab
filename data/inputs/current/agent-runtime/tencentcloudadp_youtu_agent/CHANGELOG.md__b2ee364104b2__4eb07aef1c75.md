# TencentCloudADP/youtu-agent · CHANGELOG.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [TencentCloudADP/youtu-agent](https://github.com/TencentCloudADP/youtu-agent) |
| 来源文件 | [CHANGELOG.md](https://github.com/TencentCloudADP/youtu-agent/blob/4eb07aef1c7501b419a687adfafb630187b5c00c/CHANGELOG.md) |
| 来源版本 | `4eb07aef1c7501b419a687adfafb630187b5c00c` |
| 来源目录 Tree | `9dc3d9d1fef214bcdae82f3a219f84abe4995483` |
| 来源内容 Blob | `b2ee364104b22a554a4aef4f174d4b41daa546bd` |
| 摄取时间 | `2026-12-10T10:02:34.315297+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `doc_tencentcloudadp_youtu_agent_changelog_md_1692b41f09c9` |

## 本次变化

- 新增行数 `4`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- Changelog
- v0.1.6 - 2026-12-07
- v0.1.5 - 2026-11-09
- v0.1.4 - 2026-11-06
- v0.1.3 - 2025-10-31
- v0.1.2 - 2025-10-13
- v0.1.1 - 2025-09-22
- v0.1.0
- frontend/v0.1.5 - 2025-08-29

<details>
<summary>展开完整外部原文</summary>

# Changelog

## v0.1.6 - 2026-12-07
- security(webui): every request now passes a server-side `Host` check (loopback names on the server's own port, or `UTU_WEBUI_ALLOWED_HOSTS`), and the same-origin check compares scheme, host and port instead of trusting the request's own `Host` header. Before, a page using DNS rebinding could drive a local WebUI over `/ws`, switch to a shell-enabled example agent and run commands as the operator (external report). Fix in `ad76d37`. Upgrade if you run the WebUI, especially with the default local setup. A non-loopback bind without `UTU_WEBUI_ALLOWED_HOSTS` still accepts any `Host`; it carries a token, and setting the variable is the way to tighten it.
- build(deps): require `crawl4ai>=0.9.0` (CVE-2026-53753, SC-2026-5606).

## v0.1.5 - 2026-11-09
- security(react): `ReactConverter` no longer `eval()`s the model's `Action:` text; non-JSON actions are parsed with `ast.literal_eval` and must be a dict with `name` and `arguments`. Before, with `runner: react`, a prompt-injected `Action:` could execute arbitrary Python on the host (TSRC report). Upgrade if you use the ReAct runner.

## v0.1.4 - 2026-11-06
- security(webui): fix unauthenticated remote code execution in `WebUIAgents` (CNVD report). `switch_agent` only loads configs listed by `list_agents`; `/ws` and `/upload` reject cross-origin requests (`UTU_WEBUI_ALLOWED_ORIGINS` to allow more); upload filenames are confined to the workspace; access token `UTU_WEBUI_TOKEN`, required when listening on a non-loopback address (**breaking for Docker**: set `UTU_WEBUI_TOKEN` in `.env`, or `UTU_WEBUI_ALLOW_INSECURE=true` behind an authenticating proxy). Docker docs now publish the port on `127.0.0.1` only. Upgrade if your WebUI is reachable from other hosts.

## v0.1.3 - 2025-10-31
- analysis ui: add trajectories tab by @qiuchaofan
- feat: add hooks (examples) by @Lightblues
- examples: add ppt-gen by @fpg2012 RAG example by @Lightblues
- train: add training-free GRPO branch by @pakchoi-i @YZ-Cai
- train: support rl-train @Lightblues

## v0.1.2 - 2025-10-13
- example: add ppt-gen by @fpg2012
- analysis ui: unify env variable; fix filter by tool @chaofanqiu
- ui: add file upload by @fpg2012
- example: add examples for rl @Lightblues
- tracing: add doc for phenix @Lightblues
- feat: add OrchestratorAgent @Lightblues
- enhance: refactor AynscBaseToolkit @Lightblues

## v0.1.1 - 2025-09-22
- update toolkit util scripts by @Lightblues
- LiteLLM support by @Lightblues
- Streaming support for OrchestraAgent by @fpg2012
- feat: tool maker @Lightblues
- ui: i18n, demo_universal by @fpg2012

## v0.1.0
- add `exp_analysis` frontend by @qiuchaofan
- add `CONTRIBUTING.md` by @Lightblues
- add detailed quickstart doc by @pakchoi-i
- add Docker support by @YZ-Cai

## frontend/v0.1.5 - 2025-08-29
- add the `utu_agent_ui` package by @fpg2012

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ b2ee364104b22a554a4aef4f174d4b41daa546bd

@@ -1,4 +1,8 @@

 # Changelog
+
+## v0.1.6 - 2026-12-07
+- security(webui): every request now passes a server-side `Host` check (loopback names on the server's own port, or `UTU_WEBUI_ALLOWED_HOSTS`), and the same-origin check compares scheme, host and port instead of trusting the request's own `Host` header. Before, a page using DNS rebinding could drive a local WebUI over `/ws`, switch to a shell-enabled example agent and run commands as the operator (external report). Fix in `ad76d37`. Upgrade if you run the WebUI, especially with the default local setup. A non-loopback bind without `UTU_WEBUI_ALLOWED_HOSTS` still accepts any `Host`; it carries a token, and setting the variable is the way to tighten it.
+- build(deps): require `crawl4ai>=0.9.0` (CVE-2026-53753, SC-2026-5606).
 
 ## v0.1.5 - 2026-11-09
 - security(react): `ReactConverter` no longer `eval()`s the model's `Action:` text; non-JSON actions are parsed with `ast.literal_eval` and must be a dict with `name` and `arguments`. Before, with `runner: react`, a prompt-injected `Action:` could execute arbitrary Python on the host (TSRC report). Upgrade if you use the ReAct runner.
```

</details>
