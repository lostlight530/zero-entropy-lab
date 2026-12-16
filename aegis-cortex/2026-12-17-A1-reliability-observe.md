# A1 — 2026-12-17 / 取消清理与释放完成分账

## CORTEX_RUN_HEADER
Task ID: A1
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Canonical Identity: zero/aegis/A1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-17
Logical Timezone: Asia/Shanghai
Execution Time UTC: 2026-12-16T17:05:42.087Z
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Knowledge Source: PINNED_PRIMARY_IMPLEMENTATION_PATCH
Network Status: AVAILABLE_FOR_SELECTED_SOURCE
Source Status: VERIFIED_SOURCE_SCOPE
Task Status: SUCCESS
Source Identity: openai/openai-agents-python@9d839c474599dfd4b2490a527f99c4126fe80bff
Source Authority For Claim: PRIMARY_IMPLEMENTATION_SOURCE
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Independent Verification: SOURCE_REVIEW_ONLY / UPSTREAM_TESTS_NOT_EXECUTED
Host Applicability: NOT_ESTABLISHED / NO_HOST_ADOPTION
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: NEW_PINNED_SOURCE_RELATIVE_TO_DEC16_OBSERVATION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: LOCAL_CANDIDATE_AT_AUTHORING
Repository Inspection: RESEARCH_SURFACE_ONLY
GitHub Actions Inspection: NOT_PERFORMED_FOR_RESEARCH
Write Scope: aegis-cortex/2026-12-17-A1-reliability-observe.md
Boundary Violation: NO
Host Repository Change: NO

## INPUT_RECORD
Prior observation: [2026-12-16-A1-reliability-observe.md](2026-12-16-A1-reliability-observe.md), blob 2eafde08090b92981d30aa7fd5579410377a091d; frozen main ca95317e7e7a1e632ee9b93038fb35d084d2b34a
Read current research README/evidence policy, latest W50 A4 and November A6 baseline. Their constraints retain named identity, effect receipts and uncertainty; no durable promotion follows
Prior Dec16 observation focused audio progress / terminal outcome. Today's teardown interruption is a different implementation predicate, not a repetition of those claims

## EXTERNAL_SOURCE_RECORDS
Source ID: A1-20261217-TEARDOWN
Publisher: OpenAI SDK maintainers
URL: https://github.com/openai/openai-agents-python/commit/9d839c474599dfd4b2490a527f99c4126fe80bff
Published or Updated Date: 2026-12-16T05:24:02Z (commit time, not release/deployment)
Date Checked: 2026-12-17
Source Type: fixed implementation and regression-test patch
Evidence Tier: PRIMARY_SOURCE_FOR_CODE_CLAIM
External Evidence: FIXED_IMPLEMENTATION_ONLY
Confidence: bounded source control-flow claim
Uncertainty: installed version, repeated cancellation and receiver effects not measured
Claim Not Supported: all resources always released; host adoption; production incident rate
Independent Source: NO / implementation and tests share one publisher lineage
Source blob: e6a48c35ce96e5439d8da680e786143a746478ba (src/agents/run.py)

## RAW_RELIABILITY_SIGNAL_LOG
固定实现把 sandbox cleanup 放到记忆入队的 finally 中，避免记忆写入被取消时直接跳过会话释放. 后继 f7ac2cad 进一步覆盖模型清理和 disposal 阶段，原修复并非全部 teardown 场景的终点

## FAILURE_AND_COUNTEREVIDENCE
A try/finally establishes attempted control flow when unwinding reaches it; a second cancellation at a later await or process termination can still prevent completion. The upstream test source cancels once and checks named fake-resource counters; it is not a crash-durability or remote-effect test. No upstream suite or external service was executed here
External Risk: cancellation during memory storage. Local Incident: NOT_ESTABLISHED. Existing Defense: source-level cleanup path. Measured Effectiveness: NOT_MEASURED in this host

## EVIDENCE_DELTA
NEW_EVIDENCE: exact changed finally nesting and named regression scenario
NEW_COUNTEREVIDENCE: cleanup invocation is not cleanup completion or effect reversal
UNCHANGED_BOUNDARY: no host adoption, operational defense claim, independent runtime replication or long-term promotion

## NEXT_HANDOFF
Orient must wait for this original Observe PR merge and fresh exact-body readback. Independently check language cancellation semantics, distinguish source execution intent from effect completion, and retain one-publisher lineage. W51 and December remain OPEN; W50 is retained, not rerun

## BOUNDARY_CHECK
Only one current dated research record; no host implementation, private prompt, archive, workflow, scheduler, dependency or permission modification
