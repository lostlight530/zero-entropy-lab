# Open Research / 开放科研

> **Bilingual reading guide / 双语阅读指引（2026-11-13）**  
> **中文**：本文件属于可靠状态转换、Agent Runtime 容错与执行证据边界的公开仓库说明；公开科研需要保留运行条件、来源和失败状态，不将零熵隐喻视为普遍证明；历史截止点与执行状态不因本次双语整理而改变  
> **English**: This root document belongs to fault-tolerant state transitions, agent-runtime contracts, and bounded execution evidence; Open research must preserve conditions, sources, and failures; zero-entropy terminology is not a universal proof. Historical cutoffs and execution status are not changed by this bilingual documentation update


Status: durable open-research production guide
Scope: repository-level research positioning, research-production method, scholarly-metadata boundaries, and semantic-drift governance

## Language policy / 语言政策

English is the canonical and default language for this open-research contract. Chinese text is provided as an accessibility and interpretation aid. If a wording conflict appears, the English normative text governs; repository evidence and current owning contracts still outrank either translation.

英文是本开放科研契约的默认与规范语言；中文用于辅助理解与可访问性；若中英文表述发生冲突，以英文规范文本为准，但仓库事实与当前 owning contract 的权威仍高于任何翻译；


## Authority

This file owns the durable open-research method. It does not replace implementation, architecture, repository-native methodology, evidence contracts, maintenance, release, or historical authority.

```text
current repository truth
→ native implementation / methodology / evidence contracts
→ OPEN_RESEARCH.md
→ RESEARCH_TEMPLATE.md
→ prospective research records
→ scholarly metadata / downstream indexes
```

A stricter repository-native contract wins.

## Canonical positioning

**Canonical Type:** Agent reliability and evidence-preserving research software

**One-line positioning:** Research system for agent action integrity, recovery, authorization freshness, effect identity, and valid completion in long-running autonomous tasks

**Primary domains:** agent reliability; action integrity; durable execution; authorization; evidence systems

**Non-goals:** thermodynamics laboratory; entropy-physics project; security product; foundation model; generic agent framework

```text
External Classification != Repository Identity
Inferred Topic != Canonical Research Domain
Keyword Match != Project Purpose
Scholarly Graph Representation != Repository Self-Definition
```

## Research scope and workflows / 科研范围与工作流

Repository positioning follows its declared purpose, implemented or studied research objects, and applicable public contracts. Existing canonical positioning remains unchanged.

Repository-owned workflows may implement research methods and produce bounded observations. Their substantive research role remains intact; the execution mechanism alone does not establish a research domain or scientific validity.

仓库现有定位保持不变；自有工作流的科研作用保留，执行机制本身不构成研究领域或科学有效性的证明

This repository's [native GitHub Actions lifecycle workflow](.github/workflows/nexus-life-cycle.yml) also supports repository-native research. Preserve that role. Workflow source identifies a versioned implementation; reading it does not establish that a run executed.

本仓自有 GitHub Actions 也承载科研，保留其科研作用；工作流源码存在不等于已执行

## Research-production method

The ten-repository system shares an epistemic skeleton, not a single repository method. A substantive research unit should make recoverable, where applicable: research question; falsifiable hypothesis or bounded judgment; source/evidence identity; fixed object/revision/environment identity; procedure actually executed; raw observation; counterexample/disconfirming evidence; bounded conclusion; research increment; and retest condition.

Cadence completion is not scientific progress. `NONE`, `NO_CONCLUSION`, `UNKNOWN`, `PARTIAL`, `DEGRADED`, `REFUTED`, and `INVALIDATED` remain valid outcomes when supported.

## Repository-specific method

- current execution permission
- historical prior-effect evidence
- historical effect-time authorization
- current completion evidence
- target, effect-set, membership, and temporal identity
- verifier semantic independence and delegated authority

Use `ballast/METHOD.md` and `ballast/templates/**` as the detailed operational contract

The detailed operational contract remains repository-native. This guide only makes the common open-research boundary recoverable.

## Evidence and execution discipline

```text
raw observation != interpretation
source existence != source truth
checker present != checker executed
checker pass != scientific truth
later success != earlier success
```

Unknown, unavailable, unexecuted, and unobserved states stay explicit. Do not claim reproduction, validation, adoption, citation impact, or external review without direct evidence.

## Open-science file responsibilities

- `README.md` — public orientation and stable research entry points.
- `OPEN_RESEARCH.md` — durable open-research method and positioning.
- `RESEARCH_TEMPLATE.md` — prospective bounded research-record template.
- `AUTHORS` — authorship identity.
- `LICENSE` — repository-owned reuse terms.
- `CITATION.cff` and `codemeta.json` — citation/software metadata.
- `CONTRIBUTING.md` — contribution workflow.
- `CODE_OF_CONDUCT.md` and `SECURITY.md` — community/security governance.
- `RELEASE_POLICY.md` — release/archive semantics.
- `.github/ISSUE_TEMPLATE/**` and pull-request template — reviewable change intake.

These support openness and reuse; they do not establish scientific validity.

### Data-plane and observation-plane separation / 数据层与观察口径分离

**中文**：原始状态账本、独立研究 observation、GitHub Actions 收据、定期汇总、前端数据显示和冻结归档，均不能被当成相同数据源；长期判断需要输入身份、日期、状态连续性、错误恢复与审批边界，以及实际可复核的失败／反例；旧 Jules 与当前 GPT Native 的生产者记录按原身份保存，不追改为同一执行

**English**: Raw state ledgers, independent research observations, GitHub Actions receipts, periodic aggregates, frontend displays and frozen archives are not equivalent sources. Longitudinal claims need input identity, dates, state continuity, recovery/approval boundaries and inspectable failures or counterexamples. Historical Jules and prospective GPT Native producer records retain their own identities rather than being relabeled as one run

## Scholarly metadata discipline

Before future scholarly-metadata publication or revision, preserve Canonical Type, One-line Positioning, Primary Domains, Non-goals, accurate structured subjects where supported, and 5–7 defining keywords. Do not rewrite technically precise descriptions into classifier-facing marketing copy or use keyword stuffing.

## Shadow classification

A pre-publication shadow check may compare candidate title + abstract/description against downstream topic/keyword inference.

Disposition is exactly:

```text
ALIGNED
PARTIALLY_ALIGNED
MISCLASSIFIED
CLASSIFIER_NOISE
```

Execution state is recorded separately as `RUN` or `NOT_RUN`.

If repository wording is genuinely ambiguous, repair the owning metadata. If canonical positioning is already explicit and downstream inference still drifts, record classifier noise rather than changing repository identity.

## Semantic drift audit

Periodically compare repository canonical positioning with `CITATION.cff`, CodeMeta, archive/DOI metadata, OpenAIRE, and OpenAlex representations.

- **CANONICAL_DRIFT** — repository-owned positioning surfaces disagree.
- **TRANSPORT_DRIFT** — archival/DOI projection alters coherent repository metadata.
- **DERIVATION_DRIFT** — downstream inference drifts despite coherent upstream metadata.
- **VERSION_SKEW** — archived/versioned scholarly representations are confused with later current `main`.

`DERIVATION_DRIFT != REPOSITORY_DEFECT`.

## History and correction

New findings do not silently rewrite point-in-time history.

```text
CURRENT_STATE != TASK_TIME_STATE
LATER_SUCCESS != EARLIER_SUCCESS
PUBLICATION_IDENTITY != CURRENT_MAIN
RESEARCH_PRODUCTION != MAINTENANCE != PERIODIC_AUDIT
```

Use explicit correction, reconciliation, or a new timepoint record.

## Contribution and review

Use `OPEN_RESEARCH.md` for method/positioning changes and `RESEARCH_TEMPLATE.md` for new bounded research records. State the owning surface, evidence actually inspected or executed, unresolved boundaries, and historical impact. Do not retrofit historical records merely to match the current template.

For a material review, identify the exact reviewed revision and the evidence class; if a later head changes the evidence-bearing diff, say what must be rechecked rather than transferring the earlier result. Bind reliability evidence to the exact target and effect window. A prior receipt, fresh authorization and current completion are separate observations; an Aegis external-risk comparison does not supply a Ballast local execution or incident receipt.

对重要审阅注明实际审过的修订及证据类别；若后续 head 改动了事关证据的差异，说明需重新核对的范围，不沿用旧结果。把可靠性证据绑定到确切目标和效果窗口。历史回执、当前授权与当前完成是独立观测；Aegis 的外部风险对照不能替代 Ballast 的本地执行或事故回执。

## Permanent boundary

```text
research record != capability claim
publication != validation
usage != adoption
citation != reproduction
metadata consistency != scientific correctness
external indexing != repository self-definition
```


## 中文摘要

本文件定义的是仓库长期开放科研方法，而不是新的总宪法；共同骨架包括：研究问题、可证伪假设、证据与来源身份、固定对象/版本/环境、实际执行程序、原始观测、反例检查、有界结论、研究增量与复验条件；

仓库仍由自身 implementation、methodology、evidence、history 等原生权威文件定义；OpenAlex、OpenAIRE、Zenodo、DataCite 等外部系统只能派生或传播仓库语义，不能反向定义仓库身份；

未来 scholarly metadata 应保持 canonical type、one-line positioning、primary domains、non-goals、少量高质量 subjects 与 5–7 个定义性 keywords；若外部分类偏移，先判断是否存在仓库自身歧义；没有歧义则记录为 downstream classifier noise，不为了分类器重写仓库本体；
