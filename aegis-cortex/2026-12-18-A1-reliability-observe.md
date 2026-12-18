# A1 — 2026-12-18 / 显式零重试与未设置分账

## CORTEX_RUN_HEADER
Task ID: A1
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Canonical Identity: zero/aegis/A1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-18
Logical Timezone: Asia/Shanghai
Execution Time UTC: 2026-12-18T02:41:52.149365Z
Execution Time Asia/Shanghai: 2026-12-18T10:41:52.149365+08:00
Agent: Relay / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Knowledge Source: PINNED_PRIMARY_DOCS_AND_IMPLEMENTATION
Network Status: AVAILABLE_FOR_SELECTED_SOURCE
Source Status: VERIFIED_SOURCE_SCOPE
Task Status: SUCCESS
Source Identity: openai/openai-agents-python@c54651c7b0300ea10f5c8c531799b780055dae0d
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_DOCUMENTATION
Evidence Class: EXTERNAL_SOFTWARE_SOURCE / BOUNDED_LOCAL_PREDICATE_RESULT
Independent Verification: PINNED_SOURCE_SLICE_EXECUTED_WITH_LOCAL_STAND_INS / UPSTREAM_SUITE_NOT_EXECUTED
Host Applicability: NOT_ESTABLISHED / NO_HOST_ADOPTION
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: DISTINCT_PINNED_CONFIGURATION_PREDICATE_AND_LOCAL_CONTROL
Original Execution Status: BOUNDED_SOURCE_REVIEW_AND_LOCAL_PREDICATES_EXECUTED
Current Path Status: LOCAL_CANDIDATE_AT_AUTHORING
Repository Inspection: RESEARCH_SURFACE_ONLY
GitHub Actions Inspection: NOT_PERFORMED_FOR_RESEARCH
Write Scope: aegis-cortex/2026-12-18-A1-reliability-observe.md
Boundary Violation: NO
Host Repository Change: NO

## INPUT_RECORD

- Frozen host baseline: `6d2705ab94bffb3f5ac9c7739329bef0fca49aac`
- Prior [Dec17 Observe](2026-12-17-A1-reliability-observe.md), blob `fd0cfb050336b84d09758244c69034fc3174b0d5`, examined teardown reachability; this record examines retry configuration instead
- Same-day A1 and A2 were absent at this baseline; the separate lifecycle run is not an Aegis receipt

## EXTERNAL_SOURCE_RECORDS

Source ID: A1-20261218-RETRY-PRECEDENCE
Publisher: OpenAI Agents SDK maintainers
URL: https://github.com/openai/openai-agents-python/commit/c54651c7b0300ea10f5c8c531799b780055dae0d
Published or Updated Date: 2026-12-16T21:47:30Z (Git commit time; not installation or deployment)
Date Checked: 2026-12-18
Source Type: fixed documentation patch and source
Evidence Tier: PRIMARY_SOURCE_FOR_EXACT_CONFIGURATION_AND_HELPER_CLAIMS
External Evidence: FIXED_DOCUMENTATION_AND_IMPLEMENTATION_ONLY
Confidence: high within reviewed source and fixture, externally unmeasured
Uncertainty: provider adapters, production replay and external effects not verified

- [Configuration source](https://github.com/openai/openai-agents-python/blob/c54651c7b0300ea10f5c8c531799b780055dae0d/src/agents/model_settings.py#L389-L423), blob `9b3b79e56e950b575c1a1527d3cd03b37a2c6f48`
- [Retry decision helpers](https://github.com/openai/openai-agents-python/blob/c54651c7b0300ea10f5c8c531799b780055dae0d/src/agents/run_internal/model_retry.py#L524-L591), blob `490319b7d2b7a64d9769dcf6a2840c44390e722e`
- Documentation and implementation share one publisher and are not independent corroboration

## RAW_RELIABILITY_SIGNAL_LOG

源码逐字段用 `is not None` 覆盖，区分未设置和显式 0.用 Python 3.12.16 单独执行固定源码中两组函数片段，使用标准库 dataclass 替身；在已构造的 dataclass 上用 identity 替代 backoff coercion.未安装或运行整个 SDK，未发送远端请求

| Fixture | Result |
| --- | --- |
| Run-level policy set; retry count omitted | Retained agent budget 4 and selected run-level policy |
| Run-level explicit zero over agent budget 4 | Resolved budget 0 |
| Agent initial delay 0 plus run-level maximum delay 0.2 | Both nested fields preserved |
| Explicit zero at initial stateless attempt | Provider-managed-retry suppression true; omission/positive case false |
| Explicit zero read by lock compatibility and WebSocket predicates | Lock compatibility false; WebSocket pre-event suppression true |

Ten assertions passed, including the negative control: truthiness fallback would replace zero with 4

## FAILURE_AND_COUNTEREVIDENCE

The helper results do not establish actual attempt counts across adapters, server effects, or whether an earlier external action took effect. Serialized numeric settings do not capture a runtime-only policy callback. A configured allowance of four retries does not show four attempts

Local Evidence Available: YES_FOR_EXTRACTED_PREDICATES_ONLY
Local Repository Evidence: NO_LOCAL_INCIDENT_EVIDENCE

## EVIDENCE_DELTA

Explicit zero survives nested configuration overlay and remains distinct from absence at the named controls. Keep requested settings, resolved settings, actual calls and authoritative effects separate. No adoption or doctrine promotion

## NEXT_HANDOFF

Orient waits for the original A1 merge and fresh-main blob readback. W51 and December stay OPEN

## BOUNDARY_CHECK

One dated Aegis record. No host runtime, ledger, permission, schedule, archive or dependency change
