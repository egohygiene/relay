# Repository journal live acceptance

Reviewed 2026-12-06 for [#95](https://github.com/egohygiene/relay/issues/95)
and parent [#15](https://github.com/egohygiene/relay/issues/15).
The deterministic no-billing implementation and manual/scheduled canary path
satisfy the accepted execution plan. This review adds evidence; it changes no
runtime, permissions, provider settings, release, or moving alias.

## Source and run receipts

The source reviewed is `5de708368b42601e140c58f4ab8f305fe2dc5c82`, the default
branch observed during this inspection. PR #96 delivered the journal, and
PR #97 corrected bounded candidate generation. The action, no-billing reusable
workflow, dogfood caller, and vendored Aether files have no diff from the
accepted manual revision `c1ff5e5230262048909b72afa83ef7ded4443072`.

| Gate | Run / attempt | Exact revision | Evidence inspected on 2026-12-06 |
| --- | --- | --- | --- |
| Accepted manual dispatch | [35486443830 / 1](https://github.com/egohygiene/relay/actions/runs/35486443830) | `c1ff5e5230262048909b72afa83ef7ded4443072` | Success; job steps and logs agree with the [original payload acceptance](https://github.com/egohygiene/relay/issues/95#issuecomment-5747313900). Artifact API now returns no retained artifacts. |
| First scheduled execution | [35601346275 / 1](https://github.com/egohygiene/relay/actions/runs/35601346275) | `4fa92e187a6a980fea202c8309749a204a1ccae5` | Success; action/reusable workflow use the exact run SHA. Render, Step Summary publication, and artifact upload succeeded; logs retain the upload identity/digest. Payload has expired. |
| Retained scheduled payload | [46491397856 / 1](https://github.com/egohygiene/relay/actions/runs/46491397856) | `5de708368b42601e140c58f4ab8f305fe2dc5c82` | Success; all seven files downloaded, validated and replayed byte for byte. Render, Step Summary publication, and artifact upload succeeded. |

All three inspected journal jobs declare only `actions`, `contents`, `issues`,
`pull-requests`, and `security-events` read permissions, plus GitHub's read-only
metadata scope. Logs identify `billing-acknowledged: false`; the result records
the deterministic adapter and no Copilot CLI version. Skipped manual-input and
failure-only steps are expected for a successful deterministic run; the render,
summary, and upload steps actually executed.

The manual upload receipt names artifact `10598010616` and ZIP SHA-256
`a6fd863abdd12214188f2d98dfd222f84c817d9419c7000e3e0d8c13d8bcc2ef`.
The first scheduled receipt names artifact `10639341518` and ZIP SHA-256
`f06effc59035c8888c289fb6694265a4637f2549dcee414782dccbda2a6e2add`.
These are historical upload receipts, not newly downloaded historical payloads.
The current retained payload below establishes the same execution path with
freshly inspected bytes. No new hosted workflow was dispatched for this review.

## Retained artifact and provenance

- Artifact: `relay-repository-journal-46491397856-1`, ID `15412652129`.
- ZIP: 14,685 bytes; SHA-256
  `2ede1498ab53c0f5ef4eada4b3c52a8e0a19a7870affa8005e52cdecf8c17344`,
  matching both GitHub's artifact metadata and the job upload log.
- Declared expiry: 2026-12-30T19:06:08Z. This dated review does not promise
  continuing download availability or change the 30-day retention policy.
- Repository/revision: `egohygiene/relay` at the exact retained-run SHA above.
- Reporting interval: 2026-11-23T19:05:45Z through 2026-11-30T19:05:45Z;
  generation timestamp: 2026-11-30T19:05:45Z.
- Runner: `relay.repository-journal-runner/v1`, adapter `deterministic`.
- Aether: `repository-journal@1.0.0`, lifecycle still `draft`, source
  `aa0cb090a7ca4a47f22268784af0ce34aaf69b48`, spec digest
  `330ffbc376821cff40c95ff25c8f53538a61846ced2f86d35acb6b8b10c7251b`.
  The checked-in Aether profile and every vendored file checksum validate.

| File | Recomputed SHA-256 |
| --- | --- |
| `repository-journal-evidence.json` | `9e6c1e6f292fa7de0989921d603a4d9d1d617993474f9b751cb8c3219976a548` |
| `repository-journal-candidate.json` | `9e3ac2ddc4d74a62e99570541c0c57dd0f3487f748517a1afaf1df826d54436a` |
| `aether-input.json` | `d583673aee1ac16d7e13dc2100993a6952302d963f8c5340c65c5816ff9e2fdf` |
| `repository-journal.md` | `fed00b51067257d7ed0be46a41dc674e115952d0a2ac1a845bdc4058a503964d` |
| `repository-journal.json` | `385a2a9e4a9da79dfe28c96094419c52d8f6d729d69e899f4222dc4923250f23` |
| `repository-journal-result.json` | `695a96464eb09b2ee8773e9c20dfc3d1fb2af2fdcf8c035e298e3e19288eca20` |
| `repository-journal-summary.md` | `ec4c4165295a168ee74384b06b1b1163ab6ee718b7b86fe3da81cbaba93d6e5a` |

The first five hashes match the result manifest. Result and summary hashes are
independently recorded here; the result does not claim to contain its own hash.
The evidence/candidate identity, interval, record shape, source classification,
item limits, and every candidate reference validate. The candidate has exactly
100 items in 22,680 canonical bytes, below its 65,536-byte ceiling. Re-running
the existing deterministic adapter on the captured evidence reproduces all
seven files exactly, including Aether rendering and the summary.

## Coverage and privacy

Successful execution and complete provider coverage remain separate facts.
The result and evidence completeness are both **partial**. The 51 normalized
records comprise 50 open issues and one workflow run.

| Source | Retained state |
| --- | --- |
| Merged pull requests | `empty` |
| Open pull requests | `empty` |
| Open issues | `truncated`: `pagination-bound-reached` |
| Releases | `empty` |
| Workflow runs | `complete` |
| Dependency/security | `unavailable`: `permission-unavailable` |

The summary also reports `candidate:item-limit`. Empty observations remain
distinct from unreadable sources. Neither the candidate nor this acceptance
review turns bounded issue data or unavailable security data into complete
organization, billing, or security evidence.

The three inspected journal-job logs contain no error/warning annotations and
no detected unmasked GitHub-token, bearer-token, AWS access-key or private-key
forms. This is a bounded pattern inspection, not a guarantee that arbitrary
secret formats can be recognized. Raw provider text, logs, credentials,
environment values and local paths are not copied into this review. No
consumer repository code was checked out or executed by the journal path.

## Acceptance disposition

Steps 1–10 were already accepted in #95, including the owner's explicit
no-billing acceptance profile. This inspection supplies Step 11's scheduled
execution reconciliation and confirms the merged implementation still follows
that path. Parent #15's nine criteria are covered by the reusable workflow,
immutable Aether distribution, successful manual/scheduled summary and artifact
steps, recorded provenance, optional delivery boundary, explicit permissions,
sanitized evidence and existing failure/partial-data tests. Issue closure can
follow review of this checkpoint without pretending the expired payloads were
downloaded again.

Copilot account/billing activation, Aether lifecycle promotion, release
publication and moving `v1` remain separate deferred work. No new release or
private-provider acceptance gate is introduced for the accepted no-billing path.

Local qualification: all 42 `test_repository_journal*.py` tests and
`scripts/validate_repository_journal_runtime.py validate` pass. The broad action
catalog validator already reports ten unrelated metadata findings on the clean
reviewed source: two missing SPDX identifiers, one missing action README, and
seven unadvertised action/workflow surfaces. This documentation closeout does
not claim the entire Relay repository or its CI is green.
