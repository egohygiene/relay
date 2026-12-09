# Repository Intelligence GitHub Sources

Capture actual public GitHub issue/PR inventories, exact-commit check runs and
published releases into the existing Work/Health/Releases transport contracts.
Refs [#146](https://github.com/egohygiene/relay/issues/146),
[#149](https://github.com/egohygiene/relay/issues/149),
[#150](https://github.com/egohygiene/relay/issues/150).

This experimental producer performs bounded read-only API requests and safe Git
object reads. It executes no consumer scripts, scanners or transformations,
uploads no artifact, and publishes or deploys nothing. The consumer owns its
existing site build, publication and recovery gates.

## Consumer handoff

Use the exact reviewed full Relay commit for both producer and builder. Run this
after the existing checkout at the represented commit, with `fetch-depth: 0` if
historical release commits should be admitted. The existing capture artifact
seam supports public `push` and `workflow_dispatch` events; leave ordinary PR
builds on their current no-capture path.

```yaml
# Add these steps inside the consumer's existing build job. Preserve its gates.
- id: public_sources
  if: ${{ github.event_name == 'push' || github.event_name == 'workflow_dispatch' }}
  uses: egohygiene/relay/actions/repository-intelligence-github-sources@FULL_REVIEWED_RELAY_SHA
  with:
    github-token: ${{ github.token }}
    include-titles: true
- id: capture_upload
  if: ${{ steps.public_sources.outputs.artifact-directory != '' }}
  # actions/upload-artifact v7.0.1
  uses: actions/upload-artifact@043fb46d1a93c77aae656e7c1c64a875d1fc6a0a
  with:
    name: ${{ steps.public_sources.outputs.artifact-name }}
    path: ${{ steps.public_sources.outputs.artifact-directory }}
    if-no-files-found: error
    retention-days: 7
- id: intelligence
  uses: egohygiene/relay/actions/repository-intelligence@FULL_REVIEWED_RELAY_SHA
  with:
    # Preserve the consumer's other existing native-source and output inputs.
    collect-journey: true
    search-attribution: true
    source-capture-artifact-id: ${{ steps.capture_upload.outputs.artifact-id }}
    source-capture-artifact-digest: ${{ steps.capture_upload.outputs.artifact-digest }}
    as-of: ${{ steps.public_sources.outputs.as-of }}
```

Use the capture-enabled reusable entrypoint instead when the existing consumer
uses a reusable workflow. Expose upload ID/digest and `as-of` as producer-job
outputs and pass them unchanged to `repository-intelligence-captures.yml`.
See [exact intake](../../docs/repository-capture-artifact-intake.md).

With a token, grant only the needed read permissions: `contents: read`,
`issues: read`, `pull-requests: read`, and `checks: read`. The builder's existing
artifact intake additionally needs `actions: read`. An empty token uses public
unauthenticated REST requests and their lower rate limit. Before inventory reads
and again before writing captures, public admission requires both:

- Anonymous Git smart HTTP v2 negotiation and an actual read-only `ls-refs HEAD`
  result from the exact declared repository on `github.com`. Capabilities alone,
  missing or zero HEAD objects, redirects and malformed responses never suffice.
- Exact `api.github.com` repository metadata: `private: false`, `visibility:
  public`, matching full name and numeric repository ID. This REST request uses
  the optional token when supplied; otherwise it remains anonymous.

The Git requests receive no authorization or cookie headers, use no Git process
or credential helper, reject redirects and retain normal HTTPS verification.
Raw refs, object IDs, responses and headers are discarded; HEAD never becomes
the represented source or an equality requirement on the caller's commit. The
existing exact source-commit checks remain mandatory. The receipt's unchanged
`unauthenticated-before-and-after` value identifies those actual anonymous Git
reads, with the separately required metadata checks described here.

Releases/assets/tag resolution always
use public unauthenticated reads, so a token cannot admit draft releases or
change public pagination by exposing drafts. Redirects are rejected; the token
is sent only to the fixed GitHub API origin. An exhausted anonymous release
quota stays explicit `rate_limited`/unavailable evidence; this transport repair
does not remove that source, use draft-visible authenticated pagination, or turn
unavailable evidence into a complete empty inventory. See proposed
[ADR-0012](../../docs/decisions/ADR-0012-prove-public-access-with-anonymous-git.md).

## Inputs and outputs

`sources` is a closed comma-separated selection from `work,health,releases`.
`maximum-pages` defaults to 3 and accepts 1–20 per endpoint.
`maximum-work-records` defaults to 256 and accepts 1–2,000 independently for
issues and PRs. Check runs and releases are capped at 256 each; each release has
at most 64 assets. The dedicated PR endpoint requests 50 records per page;
other endpoints retain 100. PR responses include provider bodies before the
safe field projection, so requesting 100 can exceed the existing response cap.
The page limit is unchanged: three pages can receive at most 150 PRs, and a
remaining next-page link keeps that inventory explicitly truncated. Neither a
50-record page nor a short page is treated as exhausted while a next page exists.
There are also hard limits of 128 requests, 2 MiB per response,
32 MiB total responses and a 240-second request deadline. Each request has a
15-second timeout. Git and REST share those counters. Each Git response is
further capped at 8 KiB, with the two bodies bounded to 16 KiB per public proof.
Final public admission reserves three requests, 45 seconds and 2 MiB plus 16 KiB
of response capacity before inventory can use the remainder. Both complete
fences consume six requests, including four additional Git reads; all global
limits stay unchanged and exhausted inventories retain their partial states.
No retries or rate-limit sleeps run inside this action. Git object reads have
independent ten-second bounds. A capture file is capped at 1 MiB.

On a fatal capture failure, the CLI still exits with code 3 and produces no
usable handoff. Its stderr may identify only an exact existing `CaptureError`
code: `INPUT`, `PROVIDER`, `BOUND`, `PUBLIC_ADMISSION`, `IDENTITY`, `PATH`,
`SOURCE`, `rate_limited`, `access_denied`, `provider_unavailable`, or
`collection_failed`. Unknown exception types, unknown codes, malformed arguments
and code-like provider text retain the generic denial. Exception text, causes,
provider URLs, responses, headers and tokens are never rendered. A code identifies
the existing failure category; it does not establish an underlying provider cause.

The [diagnostic source checkpoint](../../docs/evidence/capture-safe-diagnostics-2026-12-09.json)
records local non-leak and source-preservation controls for the earlier stderr-only
repair. Each source change updates the script's existing receipt self-checksum;
receipt fields, capture schemas and the public-only admission contract stay
unchanged. The separate transport repair changes how that contract is proved.
Actual hosted adoption requires a coherently selected immutable Relay revision.

The separate [public-proof source checkpoint](../../docs/evidence/github-public-proof-2026-12-09.json)
records 40 focused controls and the one actual negotiated Git-only probe. That
probe used two requests and 245 response bytes, then stopped before REST
metadata: it is no complete hosted capture, eligible seed or publication proof.

`maximum-age-seconds` defaults to 86,400 and accepts 1–2,678,400. This configures
later freshness evaluation; it never changes original observations.
`include-titles` defaults to false. Opting in retains only bounded safe public
titles/check names. Unsafe/oversized optional titles become null; check names
fall back to `GitHub check <provider-id>`. Bodies, comments, labels, actor/app
objects, emails, paths, arbitrary detail URLs, signed links and logs are absent.

Outputs are `artifact-name`, `artifact-directory`, `manifest-sha256`,
`producer-receipt` and `as-of`. All generated files live in new private
runner-temporary directories outside the consumer checkout. The existing packer
copies only the plan and selected JSON files into the exact same-run/head
artifact bundle. The separate producer receipt binds source/producer/file
hashes, original observation times, pagination, fixed outcomes and bounds; it
contains no raw responses or local paths. Its output path can be retained by a
caller-owned ordinary artifact upload, separate from the site and capture bundle.

## Mapping and incomplete evidence

This adds no canonical model and changes no existing collector lock. The owner
mapping remains the exact Hygiene/EgoLint/Observatory selections documented in
the [Work](../../docs/repository-work-collector.md),
[Health](../../docs/repository-health-collector.md), and
[Releases](../../docs/repository-release-collector.md) guides. The existing
native source plan performs all schema, semantic and normalized admission.

- Work calls the mixed Issues endpoint and the dedicated PR endpoint. PRs are
  excluded from issue records before selecting IDs, counts or titles. Provider
  numbers/IDs, states, closure reasons and timestamps remain separate. No
  relationships are inferred from bodies, closure, merge or commit messages.
  Both inventories request all states in most-recently-updated order, keeping
  bounded captures useful for current work. Repeated records in a moving paged
  inventory are deduplicated and leave the inventory explicitly incomplete.
- Health calls `commits/<exact-sha>/check-runs?filter=all`, keeps each matching
  head SHA, execution state and conclusion, and admits only canonical
  same-repository GitHub run URLs. Its optional closed `relay_capture` receipt
  carries pagination/failure state: a truncated/failed empty capture cannot
  appear complete merely because its provider total equals retained length.
  The overall producer inventory stays `partial`; complete check pagination
  cannot establish applicability of OSV, MegaLinter, Scorecard or other checks.
  Existing normalized report inputs remain separately selectable through the
  source plan; the producer does not relabel them to the current commit.
- Releases resolves the exact public tag ref and peels annotated tags. It never
  uses `target_commitish` as an alleged released commit. Missing/malformed refs,
  uninspected historical Git objects, incomplete assets and unsupported values
  leave inventory incomplete. Assets retain only public name, size and supplied
  SHA-256 (or null); no digest is invented. Tag resolution is an observation of
  that ref at capture time, without a claim that tags are immutable.
- Deployments remain explicitly `uncollected`. Generic GitHub deployment
  metadata does not independently bind an Actions run attempt, canonical
  consumer receipt or install verification. The existing reviewed release
  transport can still receive explicit public-environment/run-bound receipts
  through caller-owned producers; this action invents no deployment identity.

Received pages and their original capture boundaries survive endpoint rate
limits, permission loss, bounds or provider failure as partial evidence. With
no usable page, the selected domain remains unavailable/failed. Exhausted
pagination describes the provider's current inventory, without claiming an
atomic historical snapshot. Collection never awards progress or completion.
Failure of final public admission produces no usable source handoff. A malformed
or oversized transport fails closed before output. No prior capture directory
is reused or overwritten.

## Bounded PR pagination qualification

The December 9 repair retains the original failed Empathy capture rather than
relabeling it. A separate public read at `2026-12-09T06:46:15Z` reproduced
`BOUND` for the first 100-record PR page through the unchanged native client.
The corrected work-only capture of Empathy source
`749719937ad8f9d35c7d88eaf84c61cd799ba9b5` finished at
`2026-12-09T06:46:21Z`: 31 issues over two pages and 132 PRs over three pages,
both exhausted without rejected records or truncation. It used eight requests
and the unchanged response, total-byte, request and page budgets. No raw provider
body or header was retained.

Fourteen focused local controls cover full and short pages with next links,
exhaustion, page/record limits, failure and response-bound preservation,
moving duplicates, actual requested-size validation, unchanged other endpoints,
and deterministic transport replay across differently named paths. This is
source and local read-only API evidence. Actual provider artifact handoff,
consumer native builds, publication, live bytes and recovery remain separate
acceptance gates; an implementation merge does not establish them.
