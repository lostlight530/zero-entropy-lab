# A1 — 2026-12-13 / 提交确认、持久性与查询可见性

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A1
Canonical Identity: zero/aegis/A1
Logical Date: 2026-12-13
Logical Timezone: Asia/Shanghai
Execution Time UTC: 2026-12-13T12:24:55Z
Cadence: Daily
Loop Stage: Observe
Agent: Relay / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Source Identity: postgres/postgres@c6a647ec4cbb9415bd21fba570dfcbe9101ec2ad
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Source Authority For Claim: PRIMARY_PARAMETER_DOCUMENTATION
Independent Verification: NOT_EXECUTED
Host Applicability: DESIGN_QUESTION_ONLY / NO_HOST_ADOPTION_ESTABLISHED
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: LOCAL_VALIDATION_CANDIDATE
Task Status: SUCCESS
Network Status: AVAILABLE
Source Status: VERIFIED_SOURCE_SCOPE
Local Incident Evidence: NOT_ESTABLISHED
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
- Base main: dd96dbe3abb536246ebe5f1b0e3347a170a77536
- Dec12 A1: aegis-cortex/2026-12-12-A1-reliability-observe.md, blob eba9a42be11bf77293bbe24316de9a32f0626b29
- Dec12 A2: aegis-cortex/2026-12-12-A2-doctrine-orient.md, blob 357e904aafa5c0d661db0da1a14af9bbeff534d3
- W49 A4: aegis-cortex/2026-W49-A4-protocol-act.md, blob d68b40ca2781a92789bc49b9b2999ad276387388; fixed handoff context only
- Dec12 concerned an input-boundary validator and limits of source assertions; this observation asks what a commit acknowledgment can establish for a particular dependent read

## EXTERNAL_SOURCE_RECORDS
Source ID: PG18-WAL-COMMIT-c6a647e
URL: https://github.com/postgres/postgres/blob/c6a647ec4cbb9415bd21fba570dfcbe9101ec2ad/doc/src/sgml/config.sgml#L3177-L3257
Readable docs: https://www.postgresql.org/docs/18/runtime-config-wal.html#GUC-SYNCHRONOUS-COMMIT
Source Type: primary upstream configuration documentation, pinned REL_18_STABLE snapshot, not a new release assertion
Evidence Tier: PRIMARY_PARAMETER_DOCUMENTATION
Date Checked: 2026-12-13T12:24:55Z
Access Status: OPENED; pinned SGML file SHA-256 167ce9773a9163d156ca499a79e42de1ed2b9468a7d5cab2612c20e0e481fe7d
Independent Source: ONE_UPSTREAM_LINEAGE; published HTML is a reader entry, not corroboration by a second source
External Evidence: with synchronous standbys configured, remote_write waits for standby filesystem write, on waits for standby durable flush, and remote_apply also waits for replay. Local-only policy does not wait for a standby. If synchronous_standby_names is empty, setting remote_apply does not create a remote wait
Confidence: HIGH_FOR_DOCUMENTED_MODE_CONTRACT / UNMEASURED_FOR_RUNTIME
Uncertainty: effective per-transaction settings, actual acknowledger membership, reader routing and snapshot timing on any live cluster not measured
Local Evidence Available: NO_HOST_INCIDENT_EVIDENCE

## RAW_RELIABILITY_SIGNAL_LOG
Signal ID: PG18-ACK-IS-NOT-READ-RECEIPT
Signal: a successful response is qualified by its commit-time mode and standby configuration; not every mode certifies the same remote frontier
What Changed: the analytical question shifts from input rejection/order to output evidence scope; no upstream version change is asserted
Counterexample: a standby may durably flush WAL without yet replaying it; similarly, the same remote_apply label can have only local meaning when synchronous standby selection is empty
Control question: if the acknowledged standby did replay, is the next read actually routed to that standby and using a fresh snapshot?
Evidence Upgrade Basis: fixed primary text newly inspected; no vendor runtime, performance, incident, adoption or capacity conclusion

## NEXT_HANDOFF
Wait for this original observation to merge and reread exact main/blob before A2
Orientation should preserve local flush, standby filesystem write, durable flush and replay as distinct predicates, then add reader identity and query freshness
W50 and December are not finalized by this record

## BOUNDARY_CHECK
Only this dated Aegis observation is added; no host runtime, configuration, workflow, credentials, archive or earlier record changed
