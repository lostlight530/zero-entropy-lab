# A2 — 2026-12-13 / 将持久回执与指定读端的可见性分开

## CORTEX_RUN_HEADER
Cortex: aegis-cortex
Host Repository: zero-entropy-lab
Task ID: A2
Canonical Identity: zero/aegis/A2
Logical Date: 2026-12-13
Logical Timezone: Asia/Shanghai
Execution Time UTC: 2026-12-13T12:27:39Z
Cadence: Daily
Loop Stage: Orient
Agent: Relay / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Source Identity: postgres/postgres@c6a647ec4cbb9415bd21fba570dfcbe9101ec2ad
Source Authority For Claim: PRIMARY_PARAMETER_DOCUMENTATION
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Independent Verification: NOT_EXECUTED
Host Applicability: DESIGN_QUESTION_ONLY / NO_HOST_ADOPTION_ESTABLISHED
Local Incident Evidence: NOT_ESTABLISHED
Original Execution Status: BOUNDED_ORIENTATION_EXECUTED
Current Path Status: LOCAL_VALIDATION_CANDIDATE
Input Status: SAME_DAY_ORIGINAL_MERGED_AND_READ
Task Status: SUCCESS
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Same-day original: aegis-cortex/2026-12-13-A1-reliability-observe.md
PR: https://github.com/lostlight530/zero-entropy-lab/pull/1058
Final head: 96e9da5ea91a70321064c8a602c54a47206262cf
Observed merge and fresh-main read: 5c4280f5df6f44cb3eaaa1afc990e82c2afd0326
Exact A1 blob reread after merge: b3ede1fbb2c692b4ad1b5cf51da50cdd3ff62a1d
Primary parameter source: https://github.com/postgres/postgres/blob/c6a647ec4cbb9415bd21fba570dfcbe9101ec2ad/doc/src/sgml/config.sgml#L3177-L3257
A2 begins after this original A1 is merged; it is not a second upstream source or a vendor execution

## ORIENTATION_NOTES
- Build a receipt as a bounded claim: logical transaction, effective commit-time policy, actual named standby or acknowledged set, stage guaranteed by that policy, and dependent reader identity
- Separate guarantees from observations. A write-level acknowledgment has no replay guarantee, but physical replay may already have occurred by the time a fresh read happens
- Treat an unknown eligible standby set as missing evidence. If none were configured, a remote_apply setting still can resolve to a local wait, so choose policy plus topology rather than label alone
- Counterexample for authority transfer: a report for replay on one participating standby is not an observation for a reader routed to a different node
- Counterexample for time transfer: a preexisting reader snapshot must not be treated as a fresh, post-replay read. This is an analysis boundary, not a deployed behavior measurement
- Adaptation criterion: promote a completion claim only with an actual destination- and time-bound observation, not a generic primary success scalar

## RISK_CLASSIFICATION
External Risk: success may be consumed as a read-after-commit guarantee on the wrong recipient or under the wrong effective mode
External Claim: write, flush and replay are distinct documented standby gates, conditional on eligible synchronous configuration
Local Evidence: original A1 main/blob custody confirmed; no host PostgreSQL, topology, invocation or local incident established
Local Applicability: ANALYTICAL RELIABILITY QUESTION ONLY
Remaining Uncertainty: actual commit-time mode, eligible membership, caller snapshot, configured topology, measured replication latency and receiver effect
Measured Effectiveness: NOT_COMPUTED

## NO_DECISION_SECTION
No new production policy, deployment changes, timeout values, durable doctrine, weekly decision or month-end conclusion
W50/December remains unfinalized by this dated write; no independent human review claimed

## NEXT_HANDOFF
Preserve acknowledgment policy, observed remote frontier, named reader identity and snapshot time as distinct evidence fields in any later authorized experiment
An eventual controlled reproduction would need a separately identified receiver and an externally checkable transaction identity

## BOUNDARY_CHECK
Only this dated observation-derived orientation is added. No host runtime, workflows, credentials, archived source, prior records or scheduler changed
