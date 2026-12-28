# microsoft/agent-framework · docs/decisions/0060-python-foundry-hosting-package-split.md

> 当前有效快照. 中文说明只使用英文句号. 外部原文保持来源原貌.

## 一眼看懂

| 字段 | 值 |
| --- | --- |
| 来源仓库 | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) |
| 来源文件 | [docs/decisions/0060-python-foundry-hosting-package-split.md](https://github.com/microsoft/agent-framework/blob/e3833567accddda5dad7ac73781fc3b5f3680c82/docs/decisions/0060-python-foundry-hosting-package-split.md) |
| 来源版本 | `e3833567accddda5dad7ac73781fc3b5f3680c82` |
| 来源目录 Tree | `4511c925a313596158a909dec086549dd8f00709` |
| 来源内容 Blob | `a3fe0d75da821798f4162ec4a9ab53880d6d2db4` |
| 摄取时间 | `2026-12-15T15:50:33.743099+00:00` |
| 归属层 | `agent-runtime` |
| 可信度 | `1.0` |
| 记忆实体 | `external_doc_microsoft_agent_framework_docs_decisions_0060_python_foundry_hosting_package_split_md` |

## 本次变化

- 新增行数 `69`.
- 删除行数 `0`.
- 内容哈希变化时才生成新快照.

## 阅读导航

- Split Python Foundry hosting into a protocol-neutral core and protocol packages
- Context and Problem Statement
- Decision Drivers
- Considered Options
- Decision Outcome
- Consequences
- More Information

<details>
<summary>展开完整外部原文</summary>

---
status: proposed
contact: eavanvalkenburg
date: 2026-12-14
deciders: ["@eavanvalkenburg"]
---

# Split Python Foundry hosting into a protocol-neutral core and protocol packages

## Context and Problem Statement

`agent-framework-foundry-hosting` shipped the Responses and Invocations hosts in one package that depended on both
AgentServer protocol SDKs. The AgentServer now also offers an A2A protocol SDK, `azure-ai-agentserver-a2a`, and more
protocols may follow. A Foundry container can serve several protocols, but most applications serve one.

The package also contained `FoundryToolbox`. Its only hosting dependency is the per-request context from
`azure-ai-agentserver-core`, which adds the platform headers to Toolbox calls inside a hosted agent.

How should Python package the Foundry protocol hosts so that each protocol carries only its own dependencies and
release stage, and so that adding a protocol does not change the others?

## Decision Drivers

- Adding a protocol must not add dependencies to, or change the release stage of, existing protocols.
- An experimental A2A host must ship without affecting the release-candidate Responses and Invocations hosts.
- Shared services, such as state stores, request scopes and Foundry OAuth consent parsing, must exist once.
- Imports from `agent_framework.foundry` must not change.
- Match the .NET split in [ADR-0057](0057-dotnet-foundry-hosting-package-split.md) where it makes sense.

## Considered Options

- Keep one package and add A2A behind an optional extra.
- Split into a protocol-neutral core package and one package per protocol.

## Decision Outcome

Chosen option: "Split into a protocol-neutral core package and one package per protocol", because each protocol then
has its own dependencies and release stage, and a new protocol is a new package rather than a new extra. Extras would
make A2A asymmetric with Responses and Invocations, and every protocol would still share one version and release stage.

- `agent-framework-foundry-hosting` (RC) is the protocol-neutral core. It depends on
  `azure-ai-agentserver-core` and no protocol SDK.
- `agent-framework-foundry-hosting-responses` (RC) and `agent-framework-foundry-hosting-invocations` (RC) contain the
  existing hosts.
- `agent-framework-foundry-hosting-a2a` (alpha) contains the new experimental A2A hosts.
- `FoundryToolbox` moves to `agent-framework-foundry` as a release-candidate feature. When it runs inside a hosted
  agent, it uses the AgentServer request context and the shared consent parsing if they are installed.
- All hosts keep their lazy exports under `agent_framework.foundry`.

The A2A hosts reuse the message and artifact converters from `agent-framework-hosting-a2a`. The Responses hosts do not
reuse `agent-framework-hosting-responses`: the Responses protocol served by the Foundry AgentServer differs slightly
from the common Responses protocol, so sharing converters would cost more than it saves. Revisit this if the two
protocols converge and `agent-framework-hosting-responses` becomes stable.

### Consequences

- Good, because the A2A host can ship as alpha without changing the Responses and Invocations packages.
- Good, because applications install only the protocol SDKs they serve.
- Good, because `FoundryToolbox` no longer requires the hosting package.
- Bad, because applications must replace `agent-framework-foundry-hosting` with a protocol package in their
  requirements. The migration guide documents the change.
- Bad, because Foundry hosting tests share fixtures across packages.

The shared distribution retains its current development version until the next Python release PR. That release must
bump it to an RC and update the protocol packages' exact pins together before publishing them.

## More Information

The hosting contracts are described in [ADR-0059](0059-python-foundry-hosting-contracts.md).

</details>

<details>
<summary>展开完整版本差异</summary>

```diff
--- previous

+++ a3fe0d75da821798f4162ec4a9ab53880d6d2db4

@@ -0,0 +1,69 @@

+---
+status: proposed
+contact: eavanvalkenburg
+date: 2026-12-14
+deciders: ["@eavanvalkenburg"]
+---
+
+# Split Python Foundry hosting into a protocol-neutral core and protocol packages
+
+## Context and Problem Statement
+
+`agent-framework-foundry-hosting` shipped the Responses and Invocations hosts in one package that depended on both
+AgentServer protocol SDKs. The AgentServer now also offers an A2A protocol SDK, `azure-ai-agentserver-a2a`, and more
+protocols may follow. A Foundry container can serve several protocols, but most applications serve one.
+
+The package also contained `FoundryToolbox`. Its only hosting dependency is the per-request context from
+`azure-ai-agentserver-core`, which adds the platform headers to Toolbox calls inside a hosted agent.
+
+How should Python package the Foundry protocol hosts so that each protocol carries only its own dependencies and
+release stage, and so that adding a protocol does not change the others?
+
+## Decision Drivers
+
+- Adding a protocol must not add dependencies to, or change the release stage of, existing protocols.
+- An experimental A2A host must ship without affecting the release-candidate Responses and Invocations hosts.
+- Shared services, such as state stores, request scopes and Foundry OAuth consent parsing, must exist once.
+- Imports from `agent_framework.foundry` must not change.
+- Match the .NET split in [ADR-0057](0057-dotnet-foundry-hosting-package-split.md) where it makes sense.
+
+## Considered Options
+
+- Keep one package and add A2A behind an optional extra.
+- Split into a protocol-neutral core package and one package per protocol.
+
+## Decision Outcome
+
+Chosen option: "Split into a protocol-neutral core package and one package per protocol", because each protocol then
+has its own dependencies and release stage, and a new protocol is a new package rather than a new extra. Extras would
+make A2A asymmetric with Responses and Invocations, and every protocol would still share one version and release stage.
+
+- `agent-framework-foundry-hosting` (RC) is the protocol-neutral core. It depends on
+  `azure-ai-agentserver-core` and no protocol SDK.
+- `agent-framework-foundry-hosting-responses` (RC) and `agent-framework-foundry-hosting-invocations` (RC) contain the
+  existing hosts.
+- `agent-framework-foundry-hosting-a2a` (alpha) contains the new experimental A2A hosts.
+- `FoundryToolbox` moves to `agent-framework-foundry` as a release-candidate feature. When it runs inside a hosted
+  agent, it uses the AgentServer request context and the shared consent parsing if they are installed.
+- All hosts keep their lazy exports under `agent_framework.foundry`.
+
+The A2A hosts reuse the message and artifact converters from `agent-framework-hosting-a2a`. The Responses hosts do not
+reuse `agent-framework-hosting-responses`: the Responses protocol served by the Foundry AgentServer differs slightly
+from the common Responses protocol, so sharing converters would cost more than it saves. Revisit this if the two
+protocols converge and `agent-framework-hosting-responses` becomes stable.
+
+### Consequences
+
+- Good, because the A2A host can ship as alpha without changing the Responses and Invocations packages.
+- Good, because applications install only the protocol SDKs they serve.
+- Good, because `FoundryToolbox` no longer requires the hosting package.
+- Bad, because applications must replace `agent-framework-foundry-hosting` with a protocol package in their
+  requirements. The migration guide documents the change.
+- Bad, because Foundry hosting tests share fixtures across packages.
+
+The shared distribution retains its current development version until the next Python release PR. That release must
+bump it to an RC and update the protocol packages' exact pins together before publishing them.
+
+## More Information
+
+The hosting contracts are described in [ADR-0059](0059-python-foundry-hosting-contracts.md).
```

</details>
