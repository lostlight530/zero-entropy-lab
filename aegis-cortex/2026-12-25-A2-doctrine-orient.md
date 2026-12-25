# A2 — 2026-12-25 / 返回、成员终态与完整效果集合分别判定

## CORTEX_RUN_HEADER
Task ID: A2
Canonical Identity: zero/aegis/A2
Loop Stage: Orient
Host Repository: zero-entropy-lab
Logical Date: 2026-12-25
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Identity: CPython 3.12 asyncio.wait documentation via same-day A1
Source Authority For Claim: PRIMARY_LANGUAGE_LIBRARY_DOCUMENTATION_FOR_LIBRARY_SEMANTICS_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_MODEL_EXECUTED
Evidence Upgrade Basis: NONE_SAME_SOURCE_LINEAGE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Local Incident Evidence: NOT_ESTABLISHED
Source main: ec6e103fc11e31e27777d9d9a0e3a25f811a1fc1

## INPUT_RECORD

本日 Native A1 [PR #1135](https://github.com/lostlight530/zero-entropy-lab/pull/1135) 实际合并，从 main 回读 [精确来源](https://github.com/lostlight530/zero-entropy-lab/blob/ec6e103fc11e31e27777d9d9a0e3a25f811a1fc1/aegis-cortex/2026-12-25-A1-reliability-observe.md) blob 66ad309ddbff6eef2b75d9fa10a8f9c2aa65416e，3197 原始字节重新计算匹配，native checker 通过；实际 A2 模型于 2026-12-25T02:55:08.124712Z–02:55:08.124758Z 执行，CPython 3.12.16

## RISK_CLASSIFICATION

Risk Class: BOUNDED_EARLY_WAIT_VS_MEMBER_TERMINAL_EFFECT
External Risk: SUPPORTED_FOR_CONSTRUCTED_BOUNDARY_ONLY
Local Evidence: SYNTHETIC_FIXTURES_ONLY
Local Applicability: HOST_NOT_TESTED
Remaining Uncertainty: 真实接收者、权限、业务部分验收

## ORIENTATION_NOTES

A1 真实 FIRST_EXCEPTION 早退留有未取消 pending 成员，本日构造五例比较终态与完整两成员效果集合；取消请求不升级成实际取消

| 情形 | states | receipts | terminal | full_effect |
| --- | --- | --- | --- | --- |
| all_done | ok,ok | a,b | true | true |
| pending | error,pending | a | false | false |
| cancel_requested | error,pending | a,b | false | false |
| cancelled | error,cancelled | a | true | false |
| partial_allowed | ok,error | a | true | false |

实际五项断言通过，terminal=3/5，full_effect=1/5；前者要求成员状态皆属于 ok/error/cancelled，后者要求 all ok 和 exact a,b receipt；明确允许部分验收仍需它自己的合同，此模型不评价该部分是否成功

## NO_DECISION_SECTION

NO_DECISION；不得将调用返回、取消请求、成员结算及完整效果合并为一个成功位

## NEXT_HANDOFF

检验目标真实效果、未决工作的收尾与当前许可，单独记录取消请求与实际终态；不提升同源证据独立性

## BOUNDARY_CHECK

Boundary Violation: NO
宿主网络、生产权限、真实外部效果及第三方复验 NOT_EXECUTED
