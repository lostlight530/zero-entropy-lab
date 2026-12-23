# A1 — 2026-12-23 / Queue.join 完成记账不等于业务效果完成

## CORTEX_RUN_HEADER
Task ID: A1
Canonical Identity: zero/aegis/A1
Loop Stage: Observe
Host Repository: zero-entropy-lab
Logical Date: 2026-12-23
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Source Status: VERIFIED_SOURCE_SCOPE
Current Path Status: REVIEW_CANDIDATE
Source Identity: CPython 3.12 asyncio.Queue.join and task_done
Source Authority For Claim: PRIMARY_LANGUAGE_LIBRARY_DOCUMENTATION_FOR_LIBRARY_SEMANTICS_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE

Original source main: `f1df1b9f4e05628ade2f90d0daa137e163a4f1b9`
Delivery base after scheduled Daily merge: `4d5d265d4ecf454d7c00a220186db33557dfdba5`
Actual execution UTC: 2026-12-23T04:22:16.516709+00:00–2026-12-23T04:22:16.528198+00:00
Environment: CPython 3.12.16, local asyncio Queue, synthetic sink list

## INPUT_RECORD

Dec19–22 研究等待超时、取消与 Future 终态，本轮保持同一队列任务身份并改为队列消费的数量记账，分别控制任务结果与消费者确认，避免把 worker 终态和 receipt 账本合并

可证伪假设：空队列加 join 成功足以证明目标已完成，若两个观测完全相同而目标效果不同则否证

## EXTERNAL_SOURCE_RECORDS

Source ID: PYTHON-312-ASYNCIO-QUEUE
URL: https://docs.python.org/3.12/library/asyncio-queue.html#asyncio.Queue.join
Evidence Tier: PRIMARY_API_DOCUMENTATION
External Evidence: PUBLIC_DOC_AND_BOUNDED_LOCAL_CONTROL
Confidence: VERIFIED_FOR_LISTED_FIXTURES_ONLY
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Local Incident Evidence: NOT_ESTABLISHED
Uncertainty: 生产接收方、实际许可、宿主和独立复验未知
Accessed: 2026-12-23

文档区分 put 增加未完成计数与 task_done 减少计数；join 取决于记账而非实体验证

## RAW_RELIABILITY_SIGNAL_LOG

三组独立 asyncio.Queue，均 put job-1、get，只有成功组真正把 id 写入合成 sink，失败组只调用 task_done 或不调用；分别在 0.01 秒的本地限定窗口等待 join 并读取 qsize、sink 条目数

| 场景 | qsize | join 是否返回 | sink 条目数 |
| --- | --- | --- | --- |
| success_ack | 0 | True | 1 |
| failed_ack | 0 | True | 0 |
| unacked_failure | 0 | False | 0 |

三项结果及过量 task_done 拒绝 3/3 均实际断言通过，退出码 0；第三组在观测结束后补做清理再测过量记账，不将测试清理伪装成业务成功

最强反例是 success_ack 与 failed_ack 的可见队列状态相同，但合成目标状态不同；未确认的失败说明空队列也不能推出 join 完成

复演条件：同样队列初始化、job ID 和读取顺序；只改变是否加入 sink、是否调用 task_done；对 join 使用 asyncio.wait_for，timeout 时记录 NOT_JOINED；不访问任何外部服务

## NEXT_HANDOFF

A2 必须在同日原 A1 合并并从最新 main 读回后执行，保持队列完成记账、业务结果、效果回执和重试许可分别判断

## BOUNDARY_CHECK

Boundary Violation: NO
本地合成 sink 不是权威外部系统；无实际授权变更、真实副作用或独立第三方复验
