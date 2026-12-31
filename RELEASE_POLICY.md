# Release and Archival Policy

> **Bilingual reading guide / 双语阅读指引（2026-11-13）**  
> **中文**：本文件属于可靠状态转换、Agent Runtime 容错与执行证据边界的公开仓库说明；发布版本、归档 DOI、当前 main 和实验结果分别取证；历史截止点与执行状态不因本次双语整理而改变  
> **English**: This root document belongs to fault-tolerant state transitions, agent-runtime contracts, and bounded execution evidence; Release versions, archival DOIs, current main, and experimental results are separate evidentiary objects. Historical cutoffs and execution status are not changed by this bilingual documentation update


This repository treats `main` as the current repository state and release tags as immutable point-in-time snapshots.

## Policy

- Create a release or tag only from a reviewed and merged `main` revision.
- A release records a historical snapshot; it does not override later repository state, governance, contracts, or evidence.
- Release identifiers may be repository-specific. Do not invent a semantic version where the repository has not established one.
- Add `version`, `date-released`, DOI, SWHID, or other archival identifiers to citation metadata only after those identifiers actually exist.
- Do not rewrite historical tags or releases to reflect later corrections; publish a new release or correction record instead.
- Archive externally only after the release snapshot and its metadata have been validated.

For current repository truth, follow the repository's native implementation, evidence, governance, and recovery surfaces rather than citation or archival metadata.

## Initial archived software publication — 2026-09-16

The repository has a public Zenodo software publication dated **2026-09-16**.

- Software-family concept DOI: `10.5281/zenodo.22791081`
- Concept DOI resolver: `https://doi.org/10.5281/zenodo.22791081`
- Code repository: `https://github.com/lostlight530/zero-entropy-lab`

The concept DOI identifies this software family; the specific initial archive uses the version DOI listed in the lineage below. Neither is a moving identifier for every later `main` revision. Later repository changes must not be represented as part of the archived publication unless a new archival release explicitly includes them.

A future archived release should preserve this record as point-in-time publication history and use its own confirmed release metadata. DOI presence, citation metadata, or archival availability does not by itself establish runtime execution, scientific validity, or reproduction.

## Verified archived version lineage (2026-10-10)

The September 16 publication described above is the **initial archival snapshot**; it is not the only release now registered under this software concept. The citation/CodeMeta DOI `10.5281/zenodo.22791081` is the **concept DOI**, not the DOI for the latest specific release.

| Archived release | Published/release date | Immutable version DOI |
| --- | --- | --- |
| `v2026.09-open-research-baseline` | 2026-09-16 | [`10.5281/zenodo.22791082`](https://doi.org/10.5281/zenodo.22791082) |
| `v2026.09-natural-month-close` | 2026-09-30 | [`10.5281/zenodo.23068144`](https://doi.org/10.5281/zenodo.23068144) |
| `v2026.10-open-research-production-framework` | 2026-10-04 | [`10.5281/zenodo.23137204`](https://doi.org/10.5281/zenodo.23137204) |

The October GitHub release [`v2026.10-open-research-production-framework`](https://github.com/lostlight530/zero-entropy-lab/releases/tag/v2026.10-open-research-production-framework) reports `published_at=2026-10-04T13:00:14Z`. These identifiers are confirmed public release/DOI records, **not a claim that present `main` was frozen in that snapshot**. The existing `CITATION.cff` September 16 date remains a recorded archival baseline; do not silently rewrite it into a present-day retrieval or publication date. This documentation note creates **no new software release, DOI, prospective observation, or evidence of external research adoption**. The [independent identity audit](https://github.com/lostlight530/research-software-identity-audit) observes ten fixed software objects and remains an external control repository, not an eleventh research sample.

## Archived checkpoint — 2026-10-14

The fourth archived version is [v2026.10-fourteen-day-evidence-checkpoint](https://github.com/lostlight530/zero-entropy-lab/releases/tag/v2026.10-fourteen-day-evidence-checkpoint).

- Version DOI: [10.5281/zenodo.23365551](https://doi.org/10.5281/zenodo.23365551)
- GitHub `published_at`: `2026-10-14T11:16:09Z`
- Tagged source commit: [`f91fff87158dfc4d73cccb43244d39d08d756134`](https://github.com/lostlight530/zero-entropy-lab/tree/f91fff87158dfc4d73cccb43244d39d08d756134)
- Software-family concept DOI: [10.5281/zenodo.22791081](https://doi.org/10.5281/zenodo.22791081)

Use the version DOI for this exact checkpoint and the concept DOI for the software family. `CITATION.cff` and CodeMeta retain the family identifier and recorded September 16 baseline date. Later changes to `main` belong to subsequent repository state; the checkpoint tag remains unchanged.

### 固定软件归档与可演进的可靠性证据 / Fixed releases and evolving reliability evidence

**中文**：`main` 的代码和失败恢复研究可演进，但 Git tag 与 Zenodo version DOI 归档的仍是指定版本；concept DOI `10.5281/zenodo.22791081` 指向软件家族；只有确切来源修订、运行命令、环境、输入、输出和结果比较才能支撑新的复现主张，发布与下载统计不是系统可靠性、外部采用或科研证实

**English**: The implementation and failure-recovery research on `main` evolve, while Git tags and Zenodo version DOIs preserve specific archival snapshots; concept DOI `10.5281/zenodo.22791081` names the software family. A reproducibility claim needs source revision, actual command, environment, inputs, outputs and comparison. Releases and download counts do not measure reliability or independent scientific adoption

## Open-science reuse and research records

- Cite the software family through [CITATION.cff](CITATION.cff) or [CodeMeta](codemeta.json); cite the version DOI above when a result depends on this checkpoint.
- Use the linked tagged source commit for code inspection and retrieval, and record the revision, environment, procedure and observed result when performing a rerun.
- Follow [OPEN_RESEARCH.md](OPEN_RESEARCH.md) and the repository-native research contracts; use [RESEARCH_TEMPLATE.md](RESEARCH_TEMPLATE.md) for a new bounded research record where a more specific native template does not apply.
- Reuse repository-owned material under [LICENSE](LICENSE), preserve [authorship attribution](AUTHORS), and submit changes through [CONTRIBUTING.md](CONTRIBUTING.md).
- Keep later findings and corrections in new dated records so the archived checkpoint remains recoverable.


## Archived checkpoint — 2026-11-10

The November 10 archived repository snapshot is `v2026.11-ten-day-evidence-checkpoint`. See [current GitHub Releases](https://github.com/lostlight530/zero-entropy-lab/releases) for newer tags; the GitHub release list does not by itself verify a Zenodo archive or version DOI.

- GitHub Release: [v2026.11-ten-day-evidence-checkpoint](https://github.com/lostlight530/zero-entropy-lab/releases/tag/v2026.11-ten-day-evidence-checkpoint)
- GitHub release published: `2026-11-10T14:40:24Z`
- Tagged source commit: [`fad8bd68ad46319d6ba361ac85522c8b3e4870f6`](https://github.com/lostlight530/zero-entropy-lab/commit/fad8bd68ad46319d6ba361ac85522c8b3e4870f6)
- Zenodo exact-version record: [10.5281/zenodo.24112455](https://doi.org/10.5281/zenodo.24112455)
- Software-family concept DOI: [10.5281/zenodo.22791081](https://doi.org/10.5281/zenodo.22791081)

The Zenodo version record identifies the exact GitHub tag as its source reference. This is an immutable 2026-11-10 snapshot; subsequent changes on `main` are not part of this archive. The concept DOI remains the software-family identifier and is intentionally distinct from the version DOI.

## Additional verified archived checkpoints — 2026-12-31 metadata readback

The [DataCite family record](https://api.datacite.org/dois/10.5281/zenodo.22791081) lists ten `HasVersion` relationships as of this metadata readback. The five exact version DOIs already recorded above remain unchanged; these are the other five. Each additional DataCite version record reports `IsVersionOf` the concept DOI and an `IsSupplementTo` URL for the matching GitHub tag. The GitHub release date/time and direct tag commit were independently retrieved, and the DOI's issued date is listed separately from GitHub publication time.

| GitHub release / tag | DataCite issued date | GitHub `published_at` (UTC) | Tagged source commit | Version DOI |
| --- | --- | --- | --- | --- |
| [`v2026.10-30-evidence-snapshot`](https://github.com/lostlight530/zero-entropy-lab/releases/tag/v2026.10-30-evidence-snapshot) | 2026-10-30 | `2026-10-30T15:44:38Z` | [`2a27a262d976b6d883c54dc5669331adbeea19b0`](https://github.com/lostlight530/zero-entropy-lab/commit/2a27a262d976b6d883c54dc5669331adbeea19b0) | [`10.5281/zenodo.23811394`](https://doi.org/10.5281/zenodo.23811394) |
| [`v2026.11-twenty-day-evidence-checkpoint`](https://github.com/lostlight530/zero-entropy-lab/releases/tag/v2026.11-twenty-day-evidence-checkpoint) | 2026-11-20 | `2026-11-20T04:55:40Z` | [`d6e8084db065212f3b4dd1d949541e2d2cd71cdf`](https://github.com/lostlight530/zero-entropy-lab/commit/d6e8084db065212f3b4dd1d949541e2d2cd71cdf) | [`10.5281/zenodo.24387215`](https://doi.org/10.5281/zenodo.24387215) |
| [`v2026.11-30-evidence-checkpoint`](https://github.com/lostlight530/zero-entropy-lab/releases/tag/v2026.11-30-evidence-checkpoint) | 2026-11-30 | `2026-11-30T12:15:48Z` | [`fec8bf7812f9813e728ef1a5d9d185dea598c96e`](https://github.com/lostlight530/zero-entropy-lab/commit/fec8bf7812f9813e728ef1a5d9d185dea598c96e) | [`10.5281/zenodo.24683528`](https://doi.org/10.5281/zenodo.24683528) |
| [`v2026.12-10-d10-as-of-evidence-checkpoint`](https://github.com/lostlight530/zero-entropy-lab/releases/tag/v2026.12-10-d10-as-of-evidence-checkpoint) | 2026-12-10 | `2026-12-10T07:51:24Z` | [`f7d86b624e193b2ead909dbae1f15c33781ef07a`](https://github.com/lostlight530/zero-entropy-lab/commit/f7d86b624e193b2ead909dbae1f15c33781ef07a) | [`10.5281/zenodo.25039119`](https://doi.org/10.5281/zenodo.25039119) |
| [`v2026.12-20-d20-as-of-evidence-checkpoint`](https://github.com/lostlight530/zero-entropy-lab/releases/tag/v2026.12-20-d20-as-of-evidence-checkpoint) | 2026-12-20 | `2026-12-20T06:06:23Z` | [`0556cfbc9de0acb78744a0a4a726fbdca409c63e`](https://github.com/lostlight530/zero-entropy-lab/commit/0556cfbc9de0acb78744a0a4a726fbdca409c63e) | [`10.5281/zenodo.25440815`](https://doi.org/10.5281/zenodo.25440815) |

This is a metadata/reference reconciliation of existing records, not a new publication, archive-byte checksum verification, runtime replay, natural-month or annual close. The last listed release is the December 20 as-of evidence checkpoint. `CITATION.cff` and CodeMeta continue to identify the family DOI and the original September 16 baseline date. Refer to the version DOI and its tagged source commit for the corresponding archived snapshot.

## Current archival pointer — 2027-01-01 metadata readback

The ten-version table above retains its earlier observation boundary. The later eleventh archival release is now linked below; the [exact DataCite version record](https://api.datacite.org/dois/10.5281/zenodo.25826815) returns HTTP 200, Issued 2026-12-31, findable Software, `IsVersionOf` concept DOI `10.5281/zenodo.22791081` and `IsSupplementTo` the matching GitHub tag source URL. GitHub release publication time and direct tag commit were separately read.

| GitHub release / tag | DataCite issued date | GitHub `published_at` (UTC) | Tagged source commit | Version DOI |
| --- | --- | --- | --- | --- |
| [`v2026.12-31-evidence-snapshot`](https://github.com/lostlight530/zero-entropy-lab/releases/tag/v2026.12-31-evidence-snapshot) | 2026-12-31 | `2026-12-31T08:11:00Z` | [`ac4d1501f665a5e850e65635d6a402b55ecb23e3`](https://github.com/lostlight530/zero-entropy-lab/commit/ac4d1501f665a5e850e65635d6a402b55ecb23e3) | [`10.5281/zenodo.25826815`](https://doi.org/10.5281/zenodo.25826815) |

This forward metadata pointer does not revise the prior ten-version cutoff, verify archive bytes, create another release or change the family DOI or original CFF/CodeMeta publication date.
