# Native Roadmap and Decisions composition

Refs Relay #112, #113 and #151; parent acceptance remains #101 and organization
`.github#41`. This candidate implements native build integration, not a completed
consumer adoption, release or deployment.

The next [Work/Health capture composition slice](repository-source-capture-builds.md)
extends this boundary through fresh collector calls and the optional
`source-captures` manifest input. It preserves this canonical-source path.

The source plan is explicit: one public repository, one full represented Git
commit, one UTC observation boundary, and `--collect-roadmap` and/or
`--collect-adrs`. Both collectors use the exact supported alpha.2 owner set in
`actions/repository-intelligence/contracts/adr-collector.v1.lock.json`.
The original roadmap review CLI and its historical alpha.1 lock remain unchanged.
No consumer code runs and no provider request occurs during offline collection.

## Local build preparation

Prepare the native ADR runtime using the existing
[ADR collector guide](repository-adr-collector.md), outside the consumer checkout,
with the locked Python dependencies. That same runtime serves both sources:

```sh
python3 -I actions/repository-intelligence/scripts/prepare_repository_sources_build.py \
  --runtime /trusted/runtime \
  --repository-root /consumer \
  --repository egohygiene/identity \
  --visibility public \
  --source-commit "$SOURCE_COMMIT" \
  --observed-at "$OBSERVED_AT" \
  --collect-roadmap --collect-adrs
```

The native canonical files must actually exist at `SOURCE_COMMIT`. An opt-in
cannot materialize or approve missing ADR metadata, accepted decisions, roadmap
intent, or a publication host. Canonical Hygiene owner mode and explicitly
declared external ADR references retain the existing `--policy-owner` and
`--known-external-decisions` selections. These require Decisions collection.

The command writes only the private, untracked
`.cache/repository-intelligence/sources/projection.json`, `snapshot.json` and
`receipt.json` paths
by default. A retry removes the previous candidate before collecting. Only a
successful complete source plan writes the receipt. Invalid sources never reuse
an earlier candidate. The canonical projection accompanies its normalized snapshot for exact offline
Compare admission; it is kept private rather than added to public output. This
scratch directory is distinct from a retained Compare baseline and must not be published wholesale.

Without `--runtime`, the same wrapper acquires the immutable owner sources,
locked wheels and Rust toolchain through the existing ADR acquisition path, then
re-executes offline. Automatic acquisition currently supports Linux x86_64 and
Python 3.12. Prepared-runtime use retains its existing pinned Python requirements.
This pass did not execute either runtime path.

For separate roadmap source review, `collect_repository_roadmap_source.py`
accepts the same identity/commit/time and `--runtime`, plus an explicit `--output`
file outside the inspected checkout. Its result remains publication-denied.

## Composite action and reusable workflow

The action and reusable workflow expose `collect-roadmap: true`. Consumers that
already collect Decisions set both `collect-roadmap` and `collect-adrs` to true.
Roadmap-only consumers leave `collect-adrs` false. Existing ADR-only and external
snapshot builds retain their original paths; native collection conflicts with
`observatory-snapshot` and `observatory-comparison`.

Use the exact reviewed Relay commit when adopting the candidate:

```yaml
with:
  collect-roadmap: true
  collect-adrs: true
```

The composite action additionally accepts a trusted `source-runtime` outside the
consumer checkout for offline roadmap/combined builds. It cannot be combined
with `adr-runtime`. The reusable workflow acquires its own immutable runtime;
it does not accept a caller-selected executable runtime.

The action resolves source identity/revision/time before collection, then passes
the validated snapshot to all existing route composers and the build manifest.
No write permission, secret inheritance, Pages uploader or second deployer is
added. Consumer-owned site composition, route preservation, deployment and
historical rollback remain separate gates.

## Source mapping and conflict rules

`ROADMAP.md` metadata, heading, outcome and exit criteria use the existing bounded
roadmap extractor and pinned EgoLint source validation. Authored status and
checked criteria remain canonical intent, not proof of issue closure or human
acceptance. Roadmap record freshness follows the declared manifest `updated`
date; a freshly captured old roadmap can therefore have current collection
coverage and stale intent records.

Supported same-repository issue references survive as the owner-defined
`attributes.issue_references` URLs. They are displayed with provider state
uncollected. No issue placeholder, issue inventory, lifecycle event or readiness
award is fabricated. Cross-repository issue references remain unsupported by this
bounded adapter rather than being looked up without a public allowlist.

Decisions collection retains its complete valid-inventory admission and native
policy validation. The canonical Decisions index is still `docs/decisions/README.md`
in a combined build. Unknown/partial or invalid ADR adoption does not disappear
when Roadmap is enabled.

Composition unions canonical graph records before the pinned owner normalization;
it never concatenates generated views. Repository identity records may merge only
identical metadata and their provenance IDs. Conflicting record IDs, overlapping
collected domains, mixed repositories, commits, boundaries, versions or runtimes
are denied. Uncollected domains remain uncollected; a union cannot promote partial
inventory to complete. The first source slice covers Roadmap and Decisions;
the linked continuation adds fresh Work/Health transport captures. Collector
review artifacts are not build inputs.

## Provenance and failure behavior

`provenance.json.source_collection` binds the explicit domain receipts, represented
commit and observation boundary, exact runtime owner pins and executable digest,
collector/composer implementation hashes, canonical source hashes, nine-domain
coverage and composed snapshot/projection digests. The attachment path checks the
actual snapshot bytes before rendering. The deterministic bundle manifest covers
this provenance using the existing payload inventory. Deployment receipts and
observation clocks from a future refresh remain outside these bytes.

The public provenance schema and bundle validator both support this source plan;
legacy `adr_collection` remains supported and cannot coexist with a second native
source-plan receipt. The workflow preflight validates the new flag and protects
the private `sources` path in the same way as the existing `adr` path.

Parser, native and acquisition exceptions cross a fixed-text CLI boundary. The
existing workflow report retains the overall generation failure stage. The
capture-composition continuation also retains a bounded private `failure.json`
when its output namespace is usable. A malformed selected native source denies
this build rather than silently erasing the other source.
Failure isolation between public modules still belongs to final product
acceptance and does not authorize publishing incomplete source plans.

The native Source Build CLI can append one fixed phase to its acquisition
denial on stderr, for example `Source build: acquisition: denied (phase=cargo-fetch)`.
The allowed phases are `platform`, `owner-sources`, `python-environment`,
`wheel-download`, `wheel-install`, `rust-toolchain`, `manifest-verification`,
`cargo-fetch` and `runtime-preparation`. These labels identify the active
step, without diagnosing its cause. Failures before a trusted label, after
the bootstrap returns, or with an unknown label retain the generic message.
The exit status, private failure JSON and dependency log boundary stay unchanged.

## Review and deferred acceptance

The original implementation checkpoint was static-only. The December 10 native
qualification now exercises real canonical sources and the existing build path;
its separate [native Health composition guide](repository-native-health-composition.md)
records the exact source, input selection and remaining acceptance boundaries.
Source-intent freshness and independently bounded domain inventories remain
visible throughout composition.

Hosted scheduling, provider artifact delivery, consumer-owned complete-site
composition, deployment, rollback and live product acceptance remain separate.
Keep #112/#113/#151/#101 open where those criteria are still unproven; local
qualification does not manufacture provider receipts or source approval.

## Native interface acceptance follow-up — 2026-12-10

The earlier static-only checkpoint is historical. The Roadmap-specific proof
at Relay `05bf31c` has actual local owner/native and composite-action evidence
recorded in the [source acceptance](evidence/roadmap-source-native-2026-12-10.json)
and [build acceptance](evidence/roadmap-build-native-2026-12-10.json) records.
No collector, schema, runtime pin, workflow gate or executable product file needed
to change for these proofs.

Real `.github@21a5c3a` supplies five canonical steps at the explicit
`2026-12-10T05:03:47Z` boundary. The standalone source review and production
source-plan CLI validate through the current ADR alpha.2 runtime. The exact
checked-in composite action then executes all eight Bash stages, renders the
real Roadmap, binds the native receipt and passes the full bundle validator.
Every byte of both 33-file bundles is equal from two differently named Git
checkouts at identical source/pins/time/inputs. Tracked source and indexes remain
unchanged. This proves portable local reproduction, not GitHub scheduling or
artifact/publication acceptance.

A separate no-snapshot build executes the same eight authored stages and keeps
`Observatory roadmap unavailable`, without a native-source receipt. The opt-in
does not silently collect for existing callers. New interface tests cover
matching false defaults and boolean forwarding on workflow-call/manual inputs,
and execute the real composite preflight's five conflicting-selection denials.
The workflow still chooses its own trusted runtime; it never accepts a caller's
executable runtime path.

```sh
python3 -B -I -m unittest discover --start-directory tests \
  --pattern test_repository_roadmap_workflow.py --verbose
```

Roadmap coverage is current/observed while the captured September intent remains
stale; the other eight domains remain uncollected. The source fixture and its
hash-bound Git revision are documented in the
[collector guide](repository-roadmap-collector.md#current-alpha2-native-acceptance--2026-12-10).
Actual hosted orchestration/upload, matching consumer canaries and live
publication remain separate. The new tests and local proof do not complete
#112/#113, the composition continuation #151, final product #101 or fleet rollout
by themselves.
