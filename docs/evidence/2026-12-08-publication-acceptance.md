# Repository Intelligence publication acceptance

This read-only reconciliation for [#106](https://github.com/egohygiene/relay/issues/106)
checks the actual current Akashic and Empathy publication chains. The
[machine-readable review](2026-12-08-publication-acceptance.json) retains all
eleven checkpoint criteria and all eight original
[#33](https://github.com/egohygiene/relay/issues/33) criteria, including its two
previously checked items. Both issues remain open: current Relay reference
execution and the reviewed merge/tracker closeout remain explicit gates.

The observation is December 8 UTC. Source collection, provider execution,
deployment, historical recovery and this new readback keep separate clocks.
No workflow was dispatched, site deployed, consumer upgraded or policy ratified.

## Current consumer publication

| Consumer | Represented source / actual run | Verified result |
| --- | --- | --- |
| Akashic | `37c05735a6b0bd05e2064dcb8fae1553777412ac`; [47635455146/1](https://github.com/egohygiene/akashic/actions/runs/47635455146) | Five publication jobs succeeded. Nine archive digests, the 29-file bundle, 102-file composition and 72 preserved consumer files were checked. Fresh HTTPS matches all 101 content files, 24 canonical directory routes and 24 exact fallback redirects. |
| Empathy | `8d9857218236d6bb7065b8663aa5abe7abb8e63f`; [47877158250/1](https://github.com/egohygiene/empathy/actions/runs/47877158250) | Four publication jobs succeeded. Six archive digests and all 93 composed files were checked; the Pages tar equals the review payload. Fresh HTTPS matches every file. All 63 consumer files are preserved. |

Both manifests select the same immutable generator,
`5de708368b42601e140c58f4ab8f305fe2dc5c82`, declaring version `1.6.0`. Akashic's
provenance action uses that revision; Empathy retains
`41fe97bc69e44fdaff6b6c34ae28e4d2af22e41b`. The standalone provenance helper is
byte-identical at both pins and this review's base. Its SHA-256 is
`44ac325eefb25816ab0d45beef324a3b10579b9d565e661bf3b60d0b7a2cd077`.
Its native `verify-receipt` operation accepts both downloaded compositions and
actual receipts at their original verification epochs. That new local check
does not claim another provider execution or deployment.

The accepted repository route profile places the four core views at
`/intelligence/now/`, `/intelligence/roadmap/`, `/intelligence/decisions/` and
`/intelligence/journey/`. Consumer aliases and fallback behavior are checked as
actually declared, rather than inventing additional top-level routes.

Akashic's empty `.nojekyll` is a Pages control file in the generated composition.
The ordinary review ZIP omits it and its public URL returns 404; it is explicitly
excluded from the 101 verified public content bytes. The complete generated-site
digest still includes it. No claim that all 102 files are served is made.

Publication and source health remain distinct. Akashic publishes its invalid
anatomy state honestly; its actual collection clock is
`2026-12-06T09:54:31Z`. Empathy's latest producer-refresh run intentionally skips
native source/review collection. Neither current artifact exports a standalone
normalized snapshot or Compare pair. HTML, `summary.json` and provenance are
not relabeled as those contracts. Relay #153 owns the separately attributed
fleet handoff; missing data remains unavailable.

## Retained failure, trust and recovery evidence

Two actual failure archives are still available and were downloaded and checked:

- Akashic [47631096721/1](https://github.com/egohygiene/akashic/actions/runs/47631096721),
  artifact `15979489128`, reports `RIW-004` at generation. Its manifest and payload
  hashes match; only the allowlisted failure report was retained. Publication
  jobs were skipped and no site artifact was uploaded.
- Empathy [43555036637/1](https://github.com/egohygiene/empathy/actions/runs/43555036637),
  artifact `14097349100`, reports `RIW-002` at trust/input validation. Archive and
  payload hashes match, its remediation link names the executed immutable
  source, and its authority is `contents-read-artifact-only`.

These records retain their original different source and called-workflow pins.
They do not claim a new negative execution against either current consumer.
The [Akashic report](publication-106-reports/akashic-negative-report.json),
[Empathy report](publication-106-reports/empathy-negative-report.json) and their
manifest files preserve exact checked archive payload bytes beyond transport
retention. The JSON review records every payload hash; no raw exception or
untrusted source input is added.
Closed [#104](https://github.com/egohygiene/relay/issues/104),
[Akashic #185](https://github.com/egohygiene/akashic/issues/185) and
[Empathy #94](https://github.com/egohygiene/empathy/issues/94) retain their actual
trust/fork/scheduler evidence. Current consumer workflows retain read-only build
defaults and consumer-owned, guarded deployment jobs. No deployment or recovery
dependency was changed in this review.

Historical rollback is actual execution evidence, not a rehearsal performed now:

- Akashic's [rollback 35845966534](https://github.com/egohygiene/akashic/actions/runs/35845966534)
  and [restoration 35846087650](https://github.com/egohygiene/akashic/actions/runs/35846087650)
  keep the September source, fixed v1.3 recovery pin and original digest from
  [the completed canary](https://github.com/egohygiene/akashic/issues/185#issuecomment-5792866221).
  Job identities/conclusions were reread; expired September ZIPs were not rehashed.
- Empathy's [rollback 43555099296](https://github.com/egohygiene/empathy/actions/runs/43555099296)
  and successful [restoration 43556453334](https://github.com/egohygiene/empathy/actions/runs/43556453334)
  each have four successful jobs. The fixed historical source
  `254185272ab27b6858b8b0393af6549c205c9a8d`, Relay
  `b71b090406a3a9e4cd9f107e9d14a623bbecb127` and original/replayed site digests
  remain those in the
  [dated consumer packet](https://github.com/egohygiene/.github/blob/6c48782301199457bfea49b3af51ee15c3bc47cd/docs/reviews/2026-11-14-foundation-selected-ten.json).
  The failed first restoration and later successful retry remain distinct.

## Relay reference gap and closeout

The latest successful Relay validation found was
[42559361622/1](https://github.com/egohygiene/relay/actions/runs/42559361622),
executed November 9. All thirteen jobs succeeded. Its retained report archive
`13648513693` and native payload hashes were recomputed. GitHub reports PR head
`5ff0cc0a410abd0238958823692a5138705bf192`, while the actual called workflow and
represented synthetic merge are
`c7d17ba6168227204ccf1ee9269ee3b5c9aa4d94`; both the provider references and
`RIW-000` report agree on the latter. The site artifact had one-day retention
and is no longer available for fresh payload rehashing.
The [checked reference report](publication-106-reports/relay-reference-report.json)
and its manifest are retained as exact public payloads, separately from any
claim about the expired site bytes.

That successful historical run is not current-main proof. No hosted runs were
returned for base `615d058df0ff5be4cd646230ef368ec13072c879`. The actual
[#194 candidate run](https://github.com/egohygiene/relay/actions/runs/47682059635)
failed catalog/metadata and disposable-evidence validation; its artifact,
provenance and confirmation jobs were skipped. Earlier source checks preserve
the ten catalog findings and broader suite baseline. Consumer publication
success does not erase those results.

Before full #106/#33 acceptance, qualify the selected current Relay reference
boundary with exact run/attempt and retained artifact/provenance evidence,
resolving existing validation blockers through the owning work. Then review and
merge this reconciliation, refresh mutable canary/source status and reconcile
the original issue checkboxes. Keep #27 open for its other criteria. Final
product/release #101, portability #109 and fleet adoption in Pace #13 retain
their separate scopes.

## Validation and decision impact

The performed checks are provider identity/job inspection, fifteen current
consumer ZIP digest checks, native manifest/composition/receipt verification,
fresh live-byte comparison, two retained negative report checks, a historical
Relay success-report check and historical recovery identity/job readback.
Public evidence excludes raw private inputs, local paths, authentication and
ephemeral download links. No runtime unit suite or hosted workflow was rerun
for this documentation-only change.

ADR not required: this is bounded evidence and documentation reconciliation
under existing [ADR-0010](../../DECISIONS.md#adr-0010-separate-deterministic-repository-intelligence-builds-from-deployment-receipts),
with no interface, ownership, deployment, release or policy change.
