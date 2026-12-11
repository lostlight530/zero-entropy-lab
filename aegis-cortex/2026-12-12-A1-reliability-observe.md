# A1 — 2026-12-12 / 路径校验工作量与拒绝语义分离

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A1
Canonical Identity: zero/aegis/A1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-12
Execution Time UTC: 2026-12-11T19:04:26.925Z
Execution Time Asia/Shanghai: 2026-12-12T03:04:26.925+08:00
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Source Identity: openai/openai-agents-python@693a278e5b027ff901f76092e7f1a1f5a620b635
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SAME_ASSISTANT_PATCH_REVIEW / UPSTREAM_TESTS_NOT_EXECUTED
Host Applicability: NO_HOST_ADOPTION_ESTABLISHED
Evidence Upgrade Basis: NEW_PINNED_PATCH_AND_TEST_REVIEW_ONLY
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: LOCAL_VALIDATION_CANDIDATE
Task Status: SUCCESS
Network Status: AVAILABLE
Source Status: VERIFIED_SOURCE_SCOPE
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Knowledge Source: pinned upstream commit diff and added test bodies
Repository Inspection: OWN_CORTEX_RECORDS_ONLY_FOR_RESEARCH
GitHub Actions Inspection: NOT_PERFORMED_FOR_RESEARCH
Host Repository Change: NO
Local Incident Evidence: NOT_ESTABLISHED
Write Scope: this dated Cortex record only
Boundary Violation: NO
Base Main SHA: c3c01aaa2a8a1c2a8f0b1b3f8c94821cf32e4daa

## INPUT_RECORD
- aegis-cortex/2026-11-A6-aegis-memorize.md | blob 5c1334e2452afde19f9b01f55901d0f9890d3db1
- aegis-cortex/2026-12-11-A1-reliability-observe.md | blob 651c50eb56cc8e8972e56b1047a9d894252f4b83
- aegis-cortex/2026-12-11-A2-doctrine-orient.md | blob 7744279e375aad9477c930a989a7a8edb790f36e
- aegis-cortex/2026-W49-A4-protocol-act.md | blob d68b40ca2781a92789bc49b9b2999ad276387388
以上正文在本轮固定 main 上读取，用于对比昨日取消、诊断所有权和查找缓存边界，以及 W49/十一月不升级基线
没有把昨日结果算成今日执行
Search topics: archive path validation, path component work, duplicate and non-directory rejection
实际读取上游最新五条提交列表、选中提交完整 patch 与新增测试块
未获取所有主题的全量变化，不声称完整生态覆盖

## EXTERNAL_SOURCE_RECORDS
Source ID: OA-ARCHIVE-693a278e
Title: fix(sandbox): reuse path components during ZIP and snapshot TAR validation (#6673)
Publisher: OpenAI / openai-agents-python
URL: https://github.com/openai/openai-agents-python/commit/693a278e5b027ff901f76092e7f1a1f5a620b635
Published or Updated Date: 2026-12-11T18:46:06Z (2026-12-12 Asia/Shanghai)
Date Checked: 2026-12-11T19:04:26.925Z
Source Type: primary Git commit patch with added test bodies
Evidence Tier: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Access Status: OPENED
Independent Source: ONE_UPSTREAM_LINEAGE
External Evidence: validate_zipfile and validate_tarfile replace whole-path indexes with component IDs; added tests count hashed path components and preserve error precedence
Claim Supported: this selected source revision changes index representation while retaining explicit duplicate/non-directory rejection checks
Claim Not Supported: released installation, universal linear runtime, safe extraction under every filesystem race, host defense effectiveness
Relevance: input-boundary validation must preserve rejection semantics when optimizing lookup work
Confidence: HIGH_FOR_PATCH_PREDICATES / UNMEASURED_FOR_RUNTIME
Uncertainty: installed SDK version, wall-clock cost, adversarial coverage and live extraction behavior not measured
Local Evidence Available: NO_HOST_INCIDENT_EVIDENCE

## RAW_RELIABILITY_SIGNAL_LOG
Signal ID: ARCHIVE-COMPONENT-INDEX
Signal: ZIP and snapshot TAR validators assign IDs to (parent ID, path component), storing member and ancestor relations through those IDs
What Changed: prior full relative-path maps are replaced by members_by_path_id plus path_ids; ZIP checks parents in reversed component-ID order
Why It May Matter: repeated whole-path hashing work and validation meaning are separate engineering concerns
Evidence Tier: PRIMARY_PATCH
Confidence: HIGH_FOR_INSPECTED_SOURCE
Freshness: commit timestamp is today in logical timezone; not a package release timestamp
Possible Noise: optimization title is not evidence of measured speedup
Needs H2 Verification: preserve validation order and distinguish operation-count tests from a general complexity bound

Added ZIP test uses depth 32 and asserts hashed_components <= 8 * (depth + 1)
Snapshot TAR test covers PAX and GNU formats with the same finite operation-count assertion
Other added tests accept repeated/late directory entries and assert nearest conflicting parent or duplicate error precedence
These are inspected assertions, not locally executed outcomes
External Risk: an optimization could retain a fast path while accidentally weakening duplicate or ancestor checks; this patch explicitly retains those rejection predicates, but tests are finite
Local Incident: NOT_ESTABLISHED
Existing Defense: NOT_MEASURED
Measured Effectiveness: NOT_COMPUTED

## EVIDENCE_DELTA
NEW_EVIDENCE: one newly inspected pinned archive-validation patch with tests, different from yesterday's cancellation lifecycle predicate
CORRECTED_INTERPRETATION: operation-count evidence is not wall-clock benchmarking or comprehensive extraction safety
UNCHANGED_BOUNDARY: upstream tests NOT_EXECUTED; no SDK install, host adoption or receiver effect evidence
NEW_COUNTEREVIDENCE: intended repeated-directory acceptance means duplicate rejection is type-dependent, not blanket rejection
UNKNOWN_RETAINED: extreme-depth behavior, integration with filesystem operations, deployed package and actual timing
NEXT_RETEST_CONDITION: pin complete installed dependency graph; run collision/error-order and format cases; independently measure operations and effects

## NEXT_HANDOFF
Same-day orientation must wait for this original merge and fresh-main readback
Verify finite test bounds and intended directory exceptions without converting one upstream lineage into independent sources
W50 and December remain OPEN, no closed weekly/monthly settlement

## BOUNDARY_CHECK
New dated document only; no host code, Actions, dependencies, permissions, archive or older Jules records modified
Same assistant review is not independent human review or a second external experiment
