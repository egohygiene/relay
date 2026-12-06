# Search field-attribution acceptance

This candidate reconciles [#102](https://github.com/egohygiene/relay/issues/102)
and the matched-field criterion of the already closed supporting-view parent
[#29](https://github.com/egohygiene/relay/issues/29). Functional source:
`907757d62657fd4fbe9348b253396d51b28837f4`, based on
`047bb9909d00a480815afc312ea07edb8848e365`. The containing documentation/handoff
commit is a review candidate; neither issue closure nor merge is claimed here.

The [machine receipt](2026-12-06-search-attribution-acceptance.json) retains the
same exact source/fixture/helper/browser/bundle bindings and qualification limits.

## Existing implementation and bounded correction

The renderer, pinned owner helpers, browser labels and optional native wiring
already landed in November (`7aedc65` and `9358083`). They are qualified here,
not replaced. Observatory owns the ordered title/key/kind/state/repository
fields, aggregate relationship, Unicode normalization and complete-query
substring/participating-span behavior. Relay renders and preserves that result.

The real Chromium before control used the exact default-branch `site.js`
SHA-256 `82a0c784169bf451b3f20fb291de6e22a205e7ddc8a17371253eb16102ca6c2a`.
All 41 matching expectations already passed, but six UI assertions failed:

- A meaningful BOM query displayed “Showing the full view”.
- A meaningful query with zero admitted records hid the no-result status.
- Local resume stripped the meaningful BOM from the stored query.
- An unpaired-surrogate input escaped the normalizer guard and aborted the
  input handler with an uncaught exception.
- A valid URL query containing an internal newline was silently changed by
  the single-line HTML control before matching.
- A legacy opaque aggregate containing CR was silently changed by HTML
  attribute parsing before matching.

The correction preserves raw Search URL/resume text, considers the owner-normalized
query when reporting active filters, and handles malformed queries with explicit
recoverable unavailable status while retaining static evidence. Valid URL line
breaks display as ↵/␍ markers while matching continues to use their exact original
text until an actual edit or clear. Legacy opaque matching retains its earlier
query normalization and reads the exact decoded aggregate instead of an
HTML-normalized attribute. Other routes retain their previous behavior. In a mixed fixture, BOM
matches both its attributed title record and the legacy row whose older host
normalization treats that query as empty; this compatibility is tested.

Corrected production `site.js` SHA-256:
`516138f63a43471b76d9db126dd0c3428c3a66c0ee2c67af90f6b494f09de9b8`.
The Search renderer remains
`a971b9f5aedf4b9fabfd3ac288af1250243a866e8b6095b2d02f901ebf7d80d9`;
the stylesheet remains
`29554df761c8e3595192fe8b8dd9a3ecaebd6d199159bfc5450f77aa62021ce9`.

## Independent owner expectations

The [test vectors](../../tests/fixtures/repository-intelligence-search/README.md)
are byte-identical to Observatory commit
`485c12bc8d0f829b9bdbe7ca2bab194476876faa`: eight records, 41 query expectations
and 16 malformed mutations. Fixture SHA-256:
`b9eda6a63ca4f3f154894903fe81cab8e7189e2a23a6710d89f0ecad70b3d393`.
This test-source pin does not repin the runtime. Both immutable owner helpers
remain exactly those selected at `49a8031f2a5124ff7ab09adbda50a9a5dbe6dec2`:

| Runtime helper | SHA-256 |
| --- | --- |
| Python | `19f370893ef7dd9fa0814922f3c47ef65db0414193e61d1e9154515a521f23ca` |
| Browser JavaScript | `73a59057ded90ad87f5273e6d62db52af42bec3d3828bb0c532cb6cfa587a735` |

All 19 Search tests pass, including seven new consumer regressions over the
independently supplied expectations. They parse actual rendered attributes,
preserve every field/opaque aggregate/reference/freshness/order, reject all 16
mutations and substituted owner/browser bytes, and exclude a private malformed
record before inspecting its contents or counting it. Null titles remain null;
the actual hostile `fetch` payload survives only as escaped inert data.

Observatory's existing offline handoff harness also passes against functional
source `907757d62657fd4fbe9348b253396d51b28837f4`: nine public records, actual
Python/rendered-record agreement, partial migration, private-before-validation,
hostile/null/source/order/determinism controls and portable JavaScript
qualification of all eight records, 41 queries, 16 malformed records and six
invalid query values. This standalone owner-runtime proof is distinct from
native collector acquisition or hosted execution.

## Actual browser and accessibility checks

`tests/browser/search_attribution_regression.py` runs the production renderer,
owner-prefixed script, CSS and shared shell through local HTTP in Chromium.
All 41 independent expectations and eleven behavior groups pass:

- Ordered visible field labels, unchanged record order and legacy unavailable
  text, including repeated/overlapping/cross-field/Unicode matches.
- Meaningful BOM status, zero-result state, exact URL reload and raw local
  resume through cross-route back/forward navigation; valid raw CR/LF queries
  retain positive owner matching through reload/facets and readable display,
  with edit/clear recovery. Opaque CR aggregates likewise match exact bytes.
- Malformed Unicode query denial without page exceptions, false zero-result claims, and recovery on clear;
  incompatible record metadata denial while empty-query static evidence remains.
- Existing state/kind/freshness filters, canonical source, assertion, entity and
  time context across routes.
- Labelled keyboard query controls, Escape/reset, polite live status, text
  attribution and no horizontal overflow at 1440, 768 and 390 pixels.
- All records and canonical sources remain visible without JavaScript, with an
  explicit enhancement notice. No active hostile article script/handler/link,
  page error, console error or unexpected external request is observed.

The existing calm-UI browser harness also passes five cross-route/keyboard/
no-script groups and 60 layout observations. These are specific automated
accessibility controls, not a complete assistive-technology or WCAG audit.

The eight-vector browser fixture deliberately removes its seed manifest: its
matching controls are not canonical graph facts. It is an unsealed UI witness,
kept distinct from the complete validated bundle witness below.

## Complete production bundle equality

`tests/qualify_search_attribution_bundle.py` exports the exact functional Git
source twice, uses differently named producer and consumer roots, and drives
the existing dashboard/site/supporting renderers, manifest and full production
validator. The public synthetic same-repository snapshot contains three
owner-attributed records and one legacy record, with canonical references and
graph identities preserved. No validator or runtime is replaced.

Both complete bundles pass and all **28 files, including the manifest, are
byte-identical**. The actual manifest declares 27 payload files and 507,143
bytes, bound by digest
`sha256:10d56da4d8c5a15f76d846ca4b9fd24c2543cc9e2c846e93d0f9a1db7c5d04da`.
The sealed Search HTML SHA-256 is
`f5ab30d09c1acad60e30aad2a41f13d644703d188ca74462e0e9fa206f4b8406`.
Represented synthetic consumer revision:
`d01f89781c12438954c65453aaafb9b83b53b56d`; normalized snapshot SHA-256:
`aa22e90d16eae421a62e2470d2be846ddc51b9ff9300dda8da7a50679b3a0909`.
Generator version `1.6.0` comes from the reviewed source declaration and does
not assert a published release. A future exact source revision produces its
own source-bound digest rather than relabeling this receipt.

## Original acceptance disposition and limits

| #102 criterion | Candidate evidence |
| --- | --- |
| Accepted owner contract, without redefining it | Exact unchanged Python/JS runtime pins and fixture-source separation. |
| Exact supplied normalized matching | Independent 41-query expected outcomes, decoded rendered-record equality and actual browser checks. |
| Every participating field visible | Ordered textual labels for all-occurrence and cross-field expectations; no ranking. |
| Older snapshots explicit | Mixed attributed/legacy renderer, browser and complete-bundle controls. |
| Type/source/freshness/filter behavior intact | Original 12 tests plus native rendered envelopes, browser facets/context and canonical links. |
| Required edge fixtures | Null/hostile/multiple/repeated fields, empty/no-result, Unicode and partial-adoption controls; malformed/private negatives. |
| URL/filter/cross-route compatibility | Reload, local resume, back/forward, entity/time and facet assertions. |
| Static/accessibility/bundle/determinism | Real no-script/keyboard/layout checks plus exact validated 28-file cross-directory equality. |
| Documentation and #29 acceptance reconciled | Current Search guides and REL-RI-006 now link this source/UI proof; #29 remains closed. |

Broader validation remains honest. An 84-test selected run encountered one
pre-existing route-registry inventory assertion and 19 pre-existing action-test
subtest errors (`inputs.collect-roadmap` absent from that harness). Both failure
classes reproduce on unchanged base source. The broad action catalog retains
ten previously recorded metadata findings. These are not new Search failures,
and this candidate does not claim a fully green Relay repository or hosted CI.

Independent broader review compared real Git worktrees at `ba7378a` (246 tests)
and base `047bb99` (239 tests): both retain the same seven failures and 24 errors,
with identical failure/error identifiers. The seven added Search tests pass.
That dated comparison is separate from the later `907757d` display-only update;
it is not relabeled as a newer full-suite run.

Source/UI acceptance is reviewable here; merge and tracker closure remain later
steps. Native collector/runtime acquisition/upgrade, Compare retention, real
consumer canaries, publication, releases and frozen recovery bytes are separate
tracks. No new index, provider request, private canary, workflow dispatch,
deployment, release or upstream lock change is performed.

## Reproduction

From the source checkout, run:

```sh
python3 -m unittest discover --start-directory tests --pattern 'test_repository_intelligence_search*.py' --verbose
python3 tests/browser/search_attribution_regression.py --output /tmp/search-ui-review
python3 tests/browser/calm_ui_regression.py --output /tmp/search-shell-review
python3 tests/qualify_search_attribution_bundle.py --output /tmp/search-complete-review
```

The bundle qualifier requires a clean committed source and new external output
directory. Browser checks require Python Playwright and an installed Chromium;
they neither acquire those dependencies nor issue provider requests. Use a
fresh output path for every run. An optional `--site-script` historical input
and `--keep-going` retain the six failing pre-fix controls without changing
the current source. No claim in this review upgrades older receipts to a new
source revision.
