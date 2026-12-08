# Manual main-source Compare carrier — Relay #152

The existing artifact workflow now has an explicit `snapshot-compare` mode.
It uses the existing pinned native builder, snapshot-retention action,
Observatory comparison and source-preserving Compare composer. It uploads
ordinary review artifacts only. The default site, first-seed and fleet jobs
are unchanged; the manual trigger still has 25 inputs.

## Operator selection

Review the six-string
[baseline selection](../.github/repository-intelligence-compare-baseline.json)
in the same immutable source revision as the workflow. It selects the genuine
first Relay seed, rather than a display name, latest lookup or reconstructed
projection:

- producer `47986805057/1`, source `ed18ef48da6a943c50ff4797a2b41da9d1755d99`;
- snapshot artifact `16135970225`, ZIP digest `3e1e2ab36fa5afd8cdf7980992585f43a8591b8102e40aa954f644298583b15c`;
- original observation `2026-12-08T04:28:27Z` and retention/profile/runtime bindings;
- original canonical `snapshot:projection` digest lease, preserved exactly.

The fixed-path reader rejects absent, symlinked, oversized, duplicated,
incomplete, extra or incorrectly typed fields before source collection or
provider lookup. It executes no selected file. The existing action still owns
provider run/attempt/repository/digest/expiry admission and re-normalizes both
original projections under the exact `legacy-adr` runtime. This file is a
reviewed immutable artifact selection, not a second registry or mutable cloud
baseline pointer. Replace an expired/incompatible selection only through an
explicitly reviewed successor; never silently select latest.

After the source is reviewed on main, dispatch the already registered
`.github/workflows/repository-intelligence.yml` with `ref: main` and
`artifact-mode: snapshot-compare`, preserving the existing required defaults.
The lane permits only a public Relay manual attempt. It grants `contents: read`
and `actions: read`, has a 15-minute bound, uses immutable actions and has no
Pages, OIDC, named secret, protected environment or second deployer.

Do not start it while another run of this same workflow/ref is active: the
existing same-target cancellation group is intentionally unchanged. An
ordinary successful after snapshot must represent its own actual source/run;
do not rebind a downloaded previous pair to a new attempt.

## Artifact and native composition boundaries

The new lane takes a fresh bounded Git capture at the actual policy clock.
Both native actions use exact Relay `ed6c596d461aa7b8da18d73f948e8e49f3d7e761`,
which preserves the selected baseline's existing `legacy-adr`/`44e9` runtime lineage.
The immutable action identifies the generator; the actual wrapper workflow/run
retains its separate identity. This avoids replacing a pinned action with the
mutable main workflow's resolved source commit.
No historical clock, projection or approval is invented.

The action first validates the baseline/current pair, computes the pinned
comparison, then changes only `compare/index.html` and `build-manifest.json`
in its completed native bundle. Every other route, asset, provenance document
and source-collection receipt remains unchanged and the full bundle is
validated before and after composition.

Four ordinary artifacts remain separate:

1. the eligible current projection/snapshot/manifest artifact;
2. the independent operational upload/retention receipt;
3. the exact `comparison.json` artifact;
4. the completed native review bundle, under `dist/intelligence-compare/intelligence`.

No private work directory is uploaded as a site. The final lane gate requires
`ready` or `partial` comparison evidence, successful native composition and
actual IDs/digests for all four ordinary uploads. Upload success alone cannot
establish a usable comparison or publication. Baseline denial preserves the
prior immutable artifact and its original clocks; unavailable/expired input is
never called observed-empty or healthy.

## Actual hosted comparison and native preview

[Run 48079271197/1](https://github.com/egohygiene/relay/actions/runs/48079271197)
completed successfully at main source
`ef4aa1a0111711177f2bad24ac7e71a8586a720f`, with actual generator
`ed6c596d461aa7b8da18d73f948e8e49f3d7e761`. The genuine before observation
remains `2026-12-08T04:28:27Z`; the new after capture is
`2026-12-08T14:15:33Z`. This is a new run, separate from the preserved failed
attempt. Collection, baseline admission/composition, all ordinary uploads and
the final actual-evidence gate succeeded.

| Ordinary artifact | Actual hosted artifact |
| --- | --- |
| Current original pair and manifest | [16174039856](https://github.com/egohygiene/relay/actions/runs/48079271197/artifacts/16174039856) |
| Independent operational receipt | [16175821786](https://github.com/egohygiene/relay/actions/runs/48079271197/artifacts/16175821786) |
| Exact comparison JSON | [16174989250](https://github.com/egohygiene/relay/actions/runs/48079271197/artifacts/16174989250) |
| Native preview, including `compare/index.html` | [16175921726](https://github.com/egohygiene/relay/actions/runs/48079271197/artifacts/16175921726) |

The downloaded four ZIP digests match provider/upload evidence. The exact
native owner re-normalizes both original pairs and recomputes the hosted
comparison byte-for-byte:
`3b143aafb0bc80ea79848292f5f480e38c0c80c838641380a181073b4d0e11e7`.
It remains `partial`, with an `available` baseline. Its 32 structural records
come from eight added/eight removed entities and eight added/eight removed
Git events in the two bounded windows; this is not evidence of deleted commits
or a causal explanation.

All 30 native bundle files validate, including truthful immutable generator
provenance and the exact source receipt/current pair. The Compare page also
matches the pinned native renderer byte-for-byte. The actual manifest digest is
`66300ecfd9be5e2e9cac61d491dde1ef00f8ab35d2a0708d933093e6f84f0862`;
the bundle digest is
`2b44aab56ed98edeb611c2b92b3319a5b8fd6fa2738d8c1d13bbceb70cc47654`.

Chromium verifies the actual downloaded preview at 1440/768/390, original
before/after links, partial disclosure, 32 records, keyboard access and no
JavaScript. Page, console, request and HTTP failures are zero, and all sealed
bytes remain unchanged. Native validation uses an exact byte-identical copy under the clean EF4
consumer's `dist`, preserving the existing path boundary. These ordinary
hosted review artifacts do not establish live consumer or organization Compare.

## Earlier exact-source local qualification

The [bounded verification](evidence/main-compare-source-2026-12-08.json)
records actual first seed `47986805057/1` and canonical-main seed
`48070883002/1` at source `7c5fe2b5e06d88fbf3c88fc5df61cab5b473b4c9`.
Their original clocks are `04:28:27Z` and `13:30:36Z`. The exact native owner
produces comparison digest
`7b6522d3f8b68d37cbe7aaf69c079d25ecd01f9dbf769e67a10af14d06643a62`
with `partial` coverage and an available baseline. Both original pairs
re-normalize exactly; a full native action replay reproduces the actual
canonical-main pair byte-for-byte.

The local native composition contains 30 files: only Compare and its manifest
change, with 28 other payload files unchanged. Chromium verifies real before/
after links, partial disclosure, keyboard access, 1440/768/390 layouts and
no-JavaScript text; page, console, request and HTTP failures are zero. Every
payload byte remains sealed after that review. These are actual-source local
proofs, not a hosted Compare upload or live consumer deployment.

The two bounded eight-commit windows have 26 structural delta records and four
changed view digests. Window membership changes do not prove commits were
deleted, uncollected domains changed, defects were resolved or a causal story.
The native partial state remains visible.

Every later `snapshot-compare` provider run takes its own fresh after capture;
its exact represented commit, clock and comparison digest must be recorded
from that run, rather than copied from the local `ed18`→`7c5` proof.

## Hosted attempt and provenance correction

The first actual manual attempt, [48075731740/1](https://github.com/egohygiene/relay/actions/runs/48075731740),
ran main source `d31c5eac8d98d40204c88016028415c759a92f7f` and failed source
collection with the sanitized `acquisition: denied` result. Policy, checkout
and the fixed selection succeeded; comparison and all uploads were skipped.
There are no comparison or preview artifacts from that failed attempt. The
specific acquisition failure remains unknown; the correction below does not
claim to resolve that transport/runtime failure.

The actual metadata exposed a separate deterministic provenance error: the
pinned `db2469f` builder reported its mutable wrapper source `d31c5ea` as the
generator. The unchanged native composer would correctly reject that mismatch.
The bounded fix prioritizes an explicit trusted immutable action SHA and keeps
the original canonical-workflow fallback when no such action SHA exists. It
changes no provenance schema, wrapper identity, runtime or composition guard.
Both actions are pinned to the fixed functional source in a later commit.

The regression first reproduces four old-code failures, then passes the actual
main/captures wrapper contexts and fallback/deny controls. A complete local
native action replay uses fixed generator `ed6c596`, mutable wrapper `d31c5ea`
and actual consumer `7c5fe2b` as distinct identities. It reproduces the hosted
current pair exactly under the unchanged runtime. The unchanged composer
rejects both wrong generator pins without modifying bytes, then admits the
matching fixed pin with only Compare and its manifest changed. That remains
local qualification; the separately recorded actual run above establishes its
own provider result.

## Remaining consumer acceptance

The primary fleet assembler currently consumes snapshot pairs, not this
standalone comparison artifact. The organization Compare module must not be
promoted merely because this separate native preview exists. A live repository
consumer needs two compatible snapshots for that same repository and its
existing publisher's explicit Compare opt-in. Relay's baseline cannot become
Identity or Empathy history. Keep that consumer-owned publication/rollback and
full #152 acceptance separate; no additional deployer is introduced here.

Decision impact: ADR not required for this bounded wiring. Existing
least-privilege, immutable-source, retention and consumer-owned-publication
boundaries remain unchanged. Existing ADR proposals retain their dispositions.
