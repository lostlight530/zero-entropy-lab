## Summary

What problem does this change address, and what changed?

## Change type

- [ ] implementation / bug fix
- [ ] tests / validation
- [ ] documentation / evidence
- [ ] data / archive / state contract
- [ ] repository infrastructure / metadata
- [ ] maintenance / governance

## Affected surfaces

List the code, state, evidence, data, documentation, or public metadata affected. Note related surfaces intentionally left unchanged.

## Evidence or rationale

For runtime/state changes, identify the observed defect, invariant, or contract.

For research/evidence changes, separate external risk, local observation, local incident evidence, source identity, and inference. Keep unknown or unresolved state explicit.

## Verification performed

List exact commands, checks, or source inspections actually performed and their observed results.

For material evidence or implementation review, identify the exact PR head SHA and the revision observed by each check if different. Note whether each result is documentary inspection, a bounded rerun, or separate review, and provide a run or source link when available. For an effect or recovery claim, name the target, effect window and receipt or explicitly state its absence; an external risk report and an authorization check do not prove completion.

## Known limits / verification not performed

List material checks not run, unavailable environments, unresolved evidence, or assumptions that remain unverified.

## Data, compatibility, and historical impact

Describe migration, persistence, ledger, archive, compatibility, or point-in-time evidence impact where applicable.

## Security and privacy

Describe impact on credentials, local interfaces, external inputs, permissions, public exposure, or sensitive data. Follow `SECURITY.md` for sensitive reports.

## Publication / metadata impact

State whether README, citation metadata, release metadata, or other discovery surfaces must remain synchronized.

## Rollback

Describe the smallest safe rollback.

## Review checklist

- [ ] The diff is limited to the stated purpose.
- [ ] Tests/checks described as passing were actually executed.
- [ ] External evidence is not presented as a local incident without local evidence.
- [ ] Historical or archived evidence was not silently rewritten to match later state.
- [ ] No credentials, private data, caches, or unrelated local/generated state is included.
