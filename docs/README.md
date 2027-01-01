# Documentation Navigation / 文档导航

本目录分别保留核心约束、专题历史与公开展示维护入口；仓库根目录 README 是当前项目入口，代码、活动契约、测试和工作流决定实际实现状态

## Constitution / 核心约束

- [Zero-Entropy Constitution](brain/zero-entropy-constitution.md) — 项目架构愿景、目录职责、工程约束与文档协议。文中的“zero entropy”是项目愿景，不是物理定律或对所有执行结果的保证

## Dated research record / 有日期的研究记录

- [Reliable Agent Runtime — 2026-10-28](brain/CS_COMMEMORATION_2026-10-28_RELIABLE_AGENT_RUNTIME.md) — 明确标注为静态核查和学科研究纪念，不是本轮运行报告、历史重写或第三方认证

## Public Pages presentation / 公开展示

- [当前公开展示维护指南 / Current public-surface maintenance guide](public-surface/README.md) — [根页面源码](../index.html) 是维护入口；[Pages 部署工作流](../.github/workflows/deploy.yml) 将根页面复制到部署目录并核验上传产物身份；该工作流由 main push 或手动触发，不是全部原生运行时或实时页面可用性证明
- [Workflow-first redesign review (2026-11-13)](public-surface/2026-11-13-zero-workflow-first-review.md) — 有日期的展示调整证据；[改版前原始 HTML](public-surface/2026-11-13-pre-workflow-first-index.html) 是封存原件，不是第二个在线入口

## Interpretation boundary / 阅读边界

- 规范文档说明项目意图与约束，不自动证明代码已实现相应行为
- 有日期的研究记录保留原始观察时间，不应被当作当前运行状态
- 运行结论必须对应具体提交、命令、环境和实际执行证据

## Current implementation boundary / 当前实现对照（2026-12-30）

The constitution is the project's philosophical and engineering constraint record, not a machine-generated inventory of every current component. The following crosswalk is grounded in the [fixed repository revision](https://github.com/lostlight530/zero-entropy-lab/tree/22e41898ec45df170091f2453a3375d1bbd05804) and leaves that original text unchanged.

| Constitution concept | Native source and verification entry | Bounded interpretation |
| --- | --- | --- |
| Zero-dependency kernel and SQLite memory | [Cortex](../src/kernel/memory/cortex.py), [ledger-write regression](../tests/test_ledger_write_contract.py) | The Cortex file imports Python standard-library modules and local helpers; the named ledger regression specifies a malformed trailing line, expects `ValueError`, and asserts original temporary-file bytes remain unchanged; not proof of all ledger writes or a production failure |
| Nexus HTTP and protocol experiments | [Nexus](../src/kernel/protocol/nexus.py), [MCP protocol tests](../tests/test_mcp_zero.py), [transition declaration](../src/kernel/protocol/transition_contract.py) | The named HTTP/MCP tests specify loopback defaults, authorization and local tool discovery/invocation. `TransitionDeclaration` separately validates and serializes declared fields and fingerprints them without performing the action; neither proves public deployment or universal MCP conformance |
| Source-state and historical custody | [Harvester](../src/kernel/sensory/harvester.py), [phase 01 archive](../AGI/observation-history/phase-01/README.md), [archive custody tests](../tests/test_nexus_archive_custody.py) | The archive test checks archived-path manifest entries against exact Git bytes and distinguishes `native_retained`; the separate pending-phase fixture requires no harvest and rejects stale source state, not a claim about every future configuration |
| Deterministic lifecycle settlement | [Lifecycle guard](../src/kernel/orchestration/lifecycle_guard.py), [lifecycle tests](../tests/test_lifecycle_guard.py) | The named tests specify nominal slot, semantic versus derived hash-chain delta, world-line no-apply and rejected evidence versus runtime failure; interpreting a receipt is not evidence of successful downstream application |

- “Zero entropy” is a design metaphor; the system may still encounter uncertain external state, ambiguous evidence or changes outside its atomic boundary
- Current `data/` owns live inputs, knowledge and memory surfaces, while the sealed AGI observation archive owns a fixed historical representation; duplicate-looking historical and current path names must not be treated as one source
- Human-facing Markdown and machine-readable ledger records have different purposes, and current owning implementation determines their executable acceptance conditions
- 本次只读源码与测试定义，没有重新执行这些测试，不把代码存在、测试定义或历史叙事写成本轮生产运行结果

The historical constitution's directory and formatting language remains in its original context. Consult [Ballast method](../ballast/METHOD.md) for action-integrity study boundaries, not as evidence that all of its abstract mechanisms have been implemented in the kernel.

## Native ledger restoration and cleanup / 原生账本恢复与清理

| Entry point | Implemented boundary and existing regression |
| --- | --- |
| `rebuild_active_ledger` | Reads the canonical top-level entity and relation JSONL files, fully validates and stages records before restoring bounded batches; relation endpoints must exist in the active ledger, not merely the existing database. It reports parsed rows separately from inserted entities and relations, with existing or duplicate rows combined in `existing_or_duplicate`; it does not clear the existing database or promise a single atomic transaction for every restore. See [Nexus](../src/kernel/protocol/nexus.py) and [runtime hygiene tests](../tests/test_runtime_hygiene.py) |
| `cleanup_kernel_intermediates` | Cleans only Python tooling caches and bytecode within `src/kernel/` and `tests/`, excluding symlink directories and symlink bytecode targets; it does not directly select ordinary SQLite files, but removes each named cache directory as a whole, including any SQLite file stored inside it. SQLite preservation therefore applies outside those disposable directories; it does not traverse data, independent research or historical archives. See [cleanup tests](../tests/test_kernel_cache_cleanup.py) |

中文：恢复先完整校验活动实体与关系账本，再分批恢复至现有索引，不等于删除索引重建，也不以解析条数替代实际插入条数；清理只针对内核与测试目录中的 Python 缓存和字节码，不直接选中普通 SQLite 文件，但命名缓存目录整棵删除，置于其中的 SQLite 文件不受保留保证，独立科研和历史证据目录不进入清理范围

## Retained and current entry points

- [ChatGPT fourth-anniversary reflection](../CHATGPT_4TH_ANNIVERSARY.md) — one-time dated commemorative research, not a current task
- [Historical workflow lineage](../AGI/workflows/README.md) — historical source custody, not current runtime instructions
- The historical Constitution references former `src/scripts/` and `src/styles/` directories; those are not present on current main. Preserve the original document without applying its old paths or filenames to the current data/report contracts.

## Directory ownership and navigation / 目录职责与例外

- [AGI 历史入口](../AGI/README.md) · [原生实现](../src/kernel/README.md) · [历史审计](../historical-audits/INDEX.md) · [测试入口](../tests/README.md) · [GitHub 配置](../.github/README.md)
- [实际输入]( ../data/inputs/README.md)、知识账本和报告的叶级机器分区不重复写 README；特别是 current 的递归 Markdown 数量属于生命周期检查对象
- Phase 01 的固定 MANIFEST 库存、工作流 backups 与 revisions/snapshots 保留原件和既定目录，不进入子层新增说明；真实历史导航由对应 [Phase 01](../AGI/observation-history/phase-01/README.md) 、[工作流](../AGI/workflows/README.md) 及备份与修订入口承载
- [公开展示维护](public-surface/README.md) 管理实际部署资源，根 HTML 为独立部署，旧 src/assets 已有专属历史入口
- Kernel 五层各自保留直接源码说明，实际知识摄取与原生执行另行验证，不把代码或说明的存在等同运行

本轮新增目录说明均为维护导航，不计作新的科研执行或历史证据

## Native data directory ownership

根目录 `data/*` 由现行 gitignore 保护，仅明确准入的子目录保留，故 data 根说明位于当前文档，不强制添加忽略路径

当前活动数据由原生 Kernel 和既有生命周期产生，导航与实际状态分离

- [inputs](../data/inputs/README.md) 管理当前批准的原始输入、历史归档与来源通知
- [knowledge](../data/knowledge/README.md) 管理真值账本和索引重建关系
- [memories](../data/memories/README.md) 管理既有认知报告及原生记忆
- [cortex.db](../data/cortex.db) 是可从账本重建的 SQLite 派生索引，不等同原始账本及历史归档

现行写入与接受由 本文件现行资料合同 与 [原生内核](../src/kernel/README.md) 管理，生成对象仅在真实执行/受控纠错时更新，不增加示例数据
