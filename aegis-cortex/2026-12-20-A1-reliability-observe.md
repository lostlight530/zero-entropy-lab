# A1 — 2026-12-20 / 聚合异常与同组任务的终态分账

## CORTEX_RUN_HEADER
Task ID: A1
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Canonical Identity: zero/aegis/A1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-20
Logical Timezone: Asia/Shanghai
Execution Time UTC: 2026-12-20T01:27:30.462851Z 至 2026-12-20T01:27:30.465111Z
Agent: Relay / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: SUCCESS
Network Status: AVAILABLE_FOR_SELECTED_SOURCE
Source Status: VERIFIED_SOURCE_SCOPE
Source Identity: Python 3.12 asyncio.gather standard-library documentation
Source Authority For Claim: PRIMARY_LANGUAGE_LIBRARY_DOCUMENTATION
Evidence Class: EXTERNAL_API_DOCUMENTATION / BOUNDED_LOCAL_CONTROL
Independent Verification: NOT_EXECUTED / SAME_AUTHOR
Host Applicability: NOT_ESTABLISHED
Local Incident Evidence: NOT_ESTABLISHED
Original Execution Status: SOURCE_AND_LOCAL_CPYTHON_CONTROL_COMPLETE
Current Path Status: LOCAL_CANDIDATE_AT_AUTHORING
Boundary Violation: NO
Host Repository Change: NO

## INPUT_RECORD
[Dec19 A1](2026-12-19-A1-reliability-observe.md) 比较等待超时；本次不用超时，比较子任务失败和相邻子任务终态
Pinned repository base: d73f08deac08e4f39414bbb357cc28e4d61cc8ff

## EXTERNAL_SOURCE_RECORDS
Source ID: AEGIS-20261220-ASYNCIO-GATHER
URL: https://docs.python.org/3.12/library/asyncio-task.html#asyncio.gather
Evidence Tier: PRIMARY_DOCUMENTATION
External Evidence: 默认 gather 向等待者传播首个异常，不因此取消其他 awaitable
Confidence: 官方接口语义和有界 CPython 3.12.16 对照
Uncertainty: 不含远端 worker、多进程、断电或接收端测试
Local Evidence Available: YES / AUTHORED_STDLIB_FIXTURE_ONLY

## RAW_RELIABILITY_SIGNAL_LOG
兄弟协程先进入并等待 Event；另一协程收到进入信号后抛出预设 ValueError；捕获 gather 的异常时兄弟句柄 done=false、cancelled=false，列表空；释放 Event 并 await 后 done=true、cancelled=false，列表为 after、finally；一个定序断言组通过，列表标记不是外部效果

## NEXT_HANDOFF
A2 需读取实际交付的 A1，再核验 TaskGroup 是否改变兄弟终态；不要把取消当作回滚

## BOUNDARY_CHECK
只增加 Aegis 基线研究记录，不修改运行时、权限、依赖、工作流、历史或调度
