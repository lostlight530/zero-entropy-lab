# Dec19 local-control evidence clarification

Correction time UTC: 2026-12-19T03:43:05Z
Reviewer: Relay, maintainer-authorized documentary correction
Pinned readback main: `81cdd25096eadf249ff08a210edc5da5744675c2`
Scope: documentary successor only, no original artifact revision, experiment, Daily, cycle audit, execution window or rate increment

## Aegis Orient — actual clock observation, not merge time

Original [Aegis Orient record](https://github.com/lostlight530/zero-entropy-lab/blob/930942019e320a2a3f54a77b324e2872e3416ee1/aegis-cortex/2026-12-19-A2-doctrine-orient.md), blob `45da113f3fabb7d304b882fffaa960682ebfb03b`, [PR #1098](https://github.com/lostlight530/zero-entropy-lab/pull/1098), has a logical date and its upstream Observe merge time, but omits a timestamp for the Orient control itself

The original execution receipt prints wall-clock `2026-12-19T03:30:03Z` immediately before invoking the CPython Orient control, followed in that same successful command by `True (False, False, 1) settled-after-request (True, False)`. Interpret 03:30:03Z as the pre-invocation clock reading at second precision (11:30:03 Asia/Shanghai), not a measured finish time or duration. Observe PR #1096 had already merged at 03:29:14Z. The clock reading comes from the retained execution receipt observed during this correction, not a replay, a Git timestamp or independent clock attestation; the raw receipt is not separately archived in this repository

## Ballast — distinguish controlled stable reads from a transaction-bound pair

Original [Ballast Daily](https://github.com/lostlight530/zero-entropy-lab/blob/3a14a8097f758460d38b6ae105f20f487c1f42c0/ballast/records/2026-12-19.md), blob `4adc2c8a6f603c9f539b53392158dffa1842b12a`, [PR #1097](https://github.com/lostlight530/zero-entropy-lab/pull/1097), correctly retains the mixed-snapshot false-negative result. Its table can be read as though the positive pair after writer commit came from one explicitly held newer transaction

Read that positive row as two successive autocommit SELECTs on the fresh connection, with only a read on the old connection in between and no intervening write in the authored fixture: the reader saw generation 2 and watermark 2 from a stable committed state. It did not obtain an explicitly transaction-bound pair, and does not demonstrate atomic receipt-plus-watermark capture under concurrent writers. The old connection did hold its read transaction explicitly. Joining the old empty result to the newer watermark still produced the observed false COVERED_MISS; the conclusion that mixed cuts are unsafe is unchanged

## Reproducibility and custody boundary

The Aegis and Ballast records preserve control descriptions, selected outcomes, runtime versions and limits. They support a bounded reconstruction of the described tests, not byte-for-byte replay of the original commands or complete stdout from Git. The original local control source and full stdout were not checked into this repository; this successor does not retrospectively pin or supply a fabricated raw artifact. No claim of independent scientific replication, live external effect, actor permission or incident is promoted

No dated original research record, historical audit, structural date count, CASE or NOTES finding is revised
