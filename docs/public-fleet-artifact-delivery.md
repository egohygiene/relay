# Public fleet artifact delivery

Refs [Relay #153](https://github.com/egohygiene/relay/issues/153) and
[site #27](https://github.com/egohygiene/egohygiene.io/issues/27).

`repository-intelligence-fleet-artifact` completes the transport around the
existing offline fleet assembler. It reads only explicitly selected public
repository artifacts, invokes the pinned Observatory fleet model and retains
one ordinary handoff artifact. It does not discover a fleet, execute consumer
code, modify canonical intent, install a schedule, upload Pages or deploy.

## Exact invocation binding

The action accepts the historical explicit `plan` file or exact inline
`plan-json` with `plan-sha256`, plus the explicit UTC `as-of`. A single
`request-json` envelope can carry those three string values as
`plan_json`, `plan_sha256`, and `as_of` when a registered manual workflow has a
bounded input count. Envelope and individual fields cannot be mixed. The
original UTF-8 plan bytes are retained without reserialization in the private
runner workspace before catalog/runtime acquisition. The binder performs no
provider lookup and does not decide canonical membership.

The coordinated registered `repository-intelligence.yml` artifact-only
continuation can read a retained same-repository seed using only its ordinary
job token, then upload an ordinary fleet artifact. This avoids assuming a
cross-repository artifact credential. Its source integration and a real
successful run/attempt/upload must be reviewed independently; a local fixture
or a plan-binding pass is not hosted acquisition evidence.

A candidate branch artifact can be genuine while remaining inadmissible to a
host's canonical-main selection. In particular, the website's existing manual
fleet refresh and retained-model export keep their main-only guards. This
checkpoint does not relax those guards or transfer a branch observation into a
main publication claim.

## First branch handoff — 2026-12-08 UTC

Actual [Relay run 47989660833/1](https://github.com/egohygiene/relay/actions/runs/47989660833)
at carrier source `52767b22ea12cb8f3284c07f141cad14edfe475f` completed the
read-only fleet job and ordinary upload. Generator
`71d3e4b2ec637751e71255618fbf9026b44e6cd8` consumed the real normalized seed from
[run 47986805057/1](https://github.com/egohygiene/relay/actions/runs/47986805057),
artifact `16135970225`, preserving its `04:28:27Z` source observation and
`ed18ef48da6a943c50ff4797a2b41da9d1755d99` represented commit.

The ordinary artifact `16134774896` is a 5,752-byte ZIP with SHA-256
`979f67e44661764a3e85447b6ed201533cb7b3d52d2eee7b83919ea2b0734d6a`.
Its two files are `fleet.json` (SHA-256
`46bb78eefdfb501853192abe860d1a3de0681fc6c26d7a1910229b4b36b54ad8`)
and `fleet-artifact.json` (SHA-256
`0340a979684c918bd768ed4db16e0dd5d869dbeed84eca850a8b22527faa7710`).
The manifest declares `github-read-only` acquisition and partial assembly at
`2026-12-08T04:49:28Z`. One native Relay row has current partial Git/history
coverage; native record status remains unknown. Empathy was explicitly
unselected/unavailable and is not a native observed-empty row. Other domains
remain uncollected.

[The provider/native receipt](evidence/public-fleet-provider-2026-12-08.json)
binds the actual run/attempt, upload, branch, exact ZIP/file hashes and source
clocks. Independent captured-input replay reproduces the hosted canonical fleet
bytes, while retaining its different `captured-inputs` acquisition label. Native
controls use the genuine seed for a deliberately wrong-candidate digest followed
by explicit last-known recovery, and a tighter recovery-age policy at the same
actual clock. Those cases are controls, not invented historical refresh events.
Excluded-row invariance and missing-input behavior pass as well.

This is ordinary provider artifact evidence. The carrier is still a candidate
branch and fails the website's canonical-main producer rule by design. Website
main integration, retained-model export/receipt, live publication and recovery
remain separate. Full before/after Compare is not supplied by a single seed.

## Canonical-main handoff and failed-input preservation

Actual [seed run 48070883002/1](https://github.com/egohygiene/relay/actions/runs/48070883002)
and [fleet run 48072047943/1](https://github.com/egohygiene/relay/actions/runs/48072047943)
both completed successfully on `main` at
`7c5fe2b5e06d88fbf3c88fc5df61cab5b473b4c9`. The seed's original normalized pair
is artifact `16172991276`, with separate receipt `16172597365`. The ordinary
fleet artifact `16172267538` has ZIP SHA-256
`dbfee82e571d6e9b11cc67f1c6ec206d431947c849cd847b371c7957af972f23`;
its canonical fleet is
`84cc9aac9348d7e57ba3fd505fd97d67d50e262512422b17470c0d25d5d94438`.

[The current public provider proof](evidence/public-fleet-main-provider-2026-12-08.json)
records actual job/upload identities, exact native replay and strict manifest
validation. One Relay model preserves unknown status and partial Git/history
coverage at `13:30:36Z`; the fleet evaluation is `13:34:35Z`. The other selected
public slot, Empathy, remains unavailable. Thirty admitted directory identities
are not thirty collected Core models. Local and hosted native executable hashes
remain separately identified; exact source/lock and canonical fleet output agree.

The deliberate bad-checksum control selects the same real seed as explicit
last-known input. [Control retry 48074403887/1](https://github.com/egohygiene/relay/actions/runs/48074403887)
succeeded with ordinary artifact `16173646947`. Its exact canonical output
retains Relay as `last_known`, candidate acquisition `malformed`, and original
`13:30:36Z` observations labeled stale. The good production artifact remains
unchanged and unexpired; this control never replaces its selection. It is an
intentional invalid input, not an invented historical collector outage.

The first actual control attempt `48073177260/1` failed during preparation and
uploaded nothing. Its cause is not established by the sanitized log. Native
captured replay and a controlled provider-adapter write-path check both pass;
neither is relabeled actual provider success. The failed attempt remains recorded
separately from its successful retry.

These are ordinary data artifacts. Website export/companion receipts, reviewed
organization selection, live publication and host rollback remain separately
owned stages; this receipt does not infer them from a successful fleet job.

## Admission and compatibility

The action requires a full Relay commit pin. It optionally accepts a trusted Hygiene Git
object store, or acquires only the separately locked public catalog source selected by
`public-fleet-catalog-admission.v1.lock.json`. This fleet-only selection consumes
Hygiene #36's refreshed native public projection at immutable source
`eaee94c059e286530e739fe82a9498afd0a4bf00`, rather than validating its fields against the
historical raw catalog schema. Canonical role/gate authority remains Hygiene;
fresh identity observations do not refresh older role/gate declarations.
The shared historical `public-catalog-admission.v1.lock.json` and its mirror
continue to serve existing dependency and review-feed consumers unchanged.

The historical `public-fleet.v1.lock.json`, default `legacy-review` assembler
profile and review envelope are preserved. The opt-in `public-catalog-v1`
assembler profile changes only catalog admission. Its existing exact graph,
coverage, native validation and fleet normalization boundary remains selected.
`prepare_repository_adr_build.acquire(..., normalization_profile="public-fleet-v1")`
prepares that exact fleet runtime; no historical collector lock is rewritten.

The closed plan schema is
`actions/repository-intelligence/schemas/public-fleet-artifact-plan.v1.schema.json`.
It identifies the organization, public visibility, exact catalog revision and
selected repository rows. Each row supplies its requested represented commit
and nullable `candidate` / `last_known` selections. A selection has exact
`artifact_id`, `artifact_sha256` (ZIP bytes), `source_commit`, `run_id` and
`run_attempt`. Supply real retained values from the Compare artifact producer;
there is no latest-run/name lookup and no implicit baseline.

Public catalog admission precedes artifact selection validation, metadata
lookup, hash inspection or acquisition. Unknown/nonpublic selections are
ignored without exported names, counts, placeholders or provider diagnostics.
Each admitted repository is isolated from another's missing, expired,
inaccessible, incompatible or malformed artifact. A failed current selection
can fall back only to its explicitly selected compatible last-known capture;
original source times and represented commits remain unchanged and stale.

Each selected provider run must be completed/successful, match its exact
attempt/source commit and have the catalog's public numeric repository identity.
Artifacts must match their exact ID/name/run/repository/source binding, ZIP
digest, bounded size, lifetime and original three-file snapshot pair manifest.
Original projection and snapshot checksums remain acquisition evidence. The
exact original public projection is revalidated/re-normalized by the existing
assembler; untrusted captured views and aggregate counts are discarded.
The supported retained profiles are `legacy-adr` and `search-attribution-v1`,
each requiring its exact selected runtime lock identity. Fleet normalization
keeps its own older owner intersection and does not claim an equivalent original
snapshot digest or attributed Search migration.

Acquisition is bounded to three API requests per selected artifact and a60-second
per-selection deadline within a shared240-second fleet budget (plus at most one
in-flight15-second transport timeout). Selections not reached in that budget
remain inaccessible, while already acquired evidence still produces a partial
handoff. There is one allowlisted storage redirect and no credential forwarding to
storage. Up to64 public repositories, two explicit selections each, and the
existing bounded snapshot ZIP size are supported. The site-compatible fleet
file is capped at16MiB and its handoff manifest at1MiB; the offline review
assembler retains its independent64MiB review bound. Cross-repository artifact
permissions are not assumed: use a credential authorized for read-only public
Actions artifacts; inaccessible input remains isolated. Private/internal caller
visibility and unsupported producer events are denied without public output.

## Handoff and lifecycle

The uploaded directory contains `fleet-artifact.json` and, when any repository
is usable, `fleet.json`. The manifest binds exact fleet file bytes, catalog,
generator, owner runtime, explicit observation/expiry, producer run identity,
public availability/coverage and acquisition mode. `status` is assembly
`ready`, `partial` or `unavailable`; it is not adoption, conformance, upload,
deployment, ratification or publication success. An unavailable handoff has no
invented empty fleet. The action exposes actual ordinary upload ID/ZIP digest
separately, so a consumer can retain an exact producing run/attempt and review
packet. It never overwrites a selected artifact or baseline.

The review wrapper remains `publication: denied` and stays outside the uploaded
handoff. The host's own reviewed intake and publication boundary still applies.
Retention is1–90days (default30); an expired handoff must be refreshed. Source
aging is separately evaluated from original observations (default1day), with
explicit last-known recovery aging (default31days). No scheduler or automatic
refresh dispatch is installed. Rerun the ordinary producer with a newly reviewed
explicit plan to create a new immutable handoff; retain the prior artifact's
ID/digest if selected for recovery.

The existing site loader accepts the exact `fleet.json` through
`EGOHYGIENE_INTELLIGENCE_FLEET`, `EGOHYGIENE_INTELLIGENCE_SHA256` and the explicit
`EGOHYGIENE_INTELLIGENCE_AS_OF`. The companion site change accepts optional
`EGOHYGIENE_INTELLIGENCE_MANIFEST` and
`EGOHYGIENE_INTELLIGENCE_MANIFEST_SHA256`, checking bytes, compatibility,
lifetime and fleet binding and preserving partial assembly state. It never
imports the publication-denied review wrapper or exports acquisition metadata
to browsers. Each repository's Pages site remains its detailed destination;
the site is the fleet overview.

## Captured-input replay

`repository_fleet_artifact.py` uses the same admission path for read-only
provider acquisition and `--captured-inputs`. Captures contain, per sorted public
selection slot (`00-candidate`, `00-last_known`, etc.), `run.json`,
`artifact.json`, `artifact.zip`. They remain private operational files and are
excluded from the uploaded handoff. Captured replay is explicitly labeled;
local metadata alone never proves authenticated provider truth. The CLI
requires explicit caller identity/run/event/public visibility, generator source,
as-of, plan, consumer root and a new output in runner-temporary storage outside the consumer.
Supply the trusted catalog source explicitly for network-free captured replay.
An optional prepared runtime must also live outside the consumer checkout.

## Deferred evidence

The earlier offline-source and branch-provider records retain their dated input
and source boundaries. The current-main ordinary seed/fleet and deliberate
failed-input control above supply newer transport evidence; they do not retime
those prior records.

Actual Akashic/Empathy site artifacts do not supply the required standalone
three-file snapshot pair by themselves. Their publication cannot be relabeled
fleet production. The current partial fleet therefore retains one actual Relay
model and an explicit missing public collection slot.

Consumer-owned export/companion receipt, live publication and host
failed-refresh/rollback evidence remain separately qualified by their owning
website and organization records. Full Compare, additional real collectors,
release and explicitly authorized cross-organization/private profiles keep
their own remaining acceptance; none follows from the ordinary upload alone.

## Next three source-only candidates — 2026-12-10

The earlier provider handoffs above retain their original subjects and clocks.
The separately qualified December 9 fleet has three actual repository models:
Akashic, Empathy and Identity. Its canonical fleet digest is `0043fd68...`;
directory entries and public context rows are not collected models.

The [source-only plan fixture](../tests/fixtures/public-fleet-next-cohort/source-only-plan.json)
uses the unchanged artifact-plan schema and preserves those three exact retained
producer tuples. Holon `7de109e`, Hygiene `ff4abbb` and Relay `05bf31c` are the
next reviewed source cohort. Each still has `candidate: null` and
`last_known: null`: native source/rendering evidence does not supply a successful
provider run, upload identity, archive digest or live publication.

The existing native assembler first reproduces exactly the three observed
models; all next-cohort rows remain unavailable with no invented coverage or
snapshot. Four other explicit public context rows remain unavailable too.
Aether `7abe9b5` is the one additional admitted context required by Holon's
public dependency references. Removing it correctly denies only Holon with
`PUBLIC_BOUNDARY`; the guard is unchanged. No whole-catalog selection, alternate
registry or automatic repository discovery is added.

A separate **publication-denied local rehearsal** admits all six actual public
source projections through the same pinned native owner. The original three
remain current at the explicit `2026-12-10T05:23:58Z` evaluation. Holon, Hygiene
and Relay retain stale intent/dependency evidence despite their fresh `05:07`
collection clocks. Holon/Relay Roadmap remains uncollected; their canonical
source findings were not repaired here. Hygiene's six roadmap steps remain
collected. The resulting local six-model digest is `94467970...`; it is not a
provider artifact or a replacement for the published three-model selection.

The [qualification metadata](../tests/fixtures/public-fleet-next-cohort/qualification.json)
binds exact sources, original captured input hashes, normalization receipts,
context selection, full digests and profile limitations. Hygiene uses its
separate complete-03 action profile with Dependencies disabled; its earlier
local qualification is not relabeled as the same pair. Captures, full snapshots
and transport data remain private operational inputs rather than committed
generated state.

Six regression methods execute schema/provider-selection denials and the real
three/six-model owner path, including the missing-context control:

```sh
RELAY_PUBLIC_FLEET_RUNTIME=/trusted/fleet-runtime \
RELAY_PUBLIC_CATALOG_REPOSITORY=/trusted/hygiene-git \
RELAY_FLEET_COHORT_INPUTS=/retained/qualified-public-projections \
python3 -B -I -m unittest discover --start-directory tests \
  --pattern test_public_fleet_next_cohort.py --verbose
```

Input files must match the recorded hashes; missing runtime/captures cause
explicit skips, not acceptance. No native local checksum can stand in for the
closed provider selection object. After the consumer PRs and exact owner pins
are reviewed, the next gate is an actual successful native producer and ordinary
three-file snapshot upload per new repository. Only then select real run,
attempt, source, artifact ID and ZIP digest through the existing action. At use,
recheck artifact expiry and original source ages; this dated fixture does not
keep evidence current or install a refresh schedule. Host export/review/Pages,
navigation evidence, recovery, broader #153 acceptance and fleet rollout remain
separate. No workflow, schema, executable producer or publication state changes
in this checkpoint.

## Actual next-cohort provider archives — 2026-12-13

The [exact new provider plan](evidence/public-fleet-cohort-plan-2026-12-13.json)
is a separate successor to the unchanged December10 source-only fixture. Its
five-field selections come from genuine main producer snapshot archives, with
explicit real baseline selections. The
[qualification](evidence/public-fleet-cohort-provider-2026-12-13.json) binds native
re-normalization, source ages, original pair/profile hashes and actual controls.
It records any separately qualified ordinary fleet upload independently.

The six native subjects retain old Akashic/Empathy/Identity tuples and real new
Hygiene/Holon/Relay evidence. Four public contexts remain unavailable; Aether
has no candidate or last-known model. The upgraded Hygiene dependency profile
now references Aether too. Omission denies affected current sources; only an
explicit compatible real baseline may preserve a last-known subject. Original
source clocks, denied Holon Roadmap, stale intent, failed producer attempts and
all publication/identity/human gates survive.

This is the existing registry-free fleet transport and owner normalization.
An artifact-backed source model, actual ordinary fleet upload, host selection,
Pages publication and live acceptance are distinct evidence. The old local
six-projection rehearsal is not relabeled as provider production. No scheduler,
new publisher, source-state promotion or complete153/31 acceptance is introduced.

The [actual six-model upload proof](evidence/public-fleet-cohort-upload-2026-12-13.json) binds successful main
run49046266555/1 at carrier `a058a330a2e86408dfa654abbbe73cd7cdaf731c`,
ordinary artifact16646774619, ZIP `5816a148422c61ef2b72ce569d596c2b678949e0a333bf7634f29de9919a349f`,
canonical fleet `72aa9bbca2009fcbc3bca1d2db2cceba6840586984e877a03181d4770959ddd4`
and raw manifest `3150cafec43cdcdc260f788b2c0465fd74c09c2d28389fb8ba66c586bb76918b`.
Its evaluation remains2026-12-13T00:32:22Z. Required policy/fleet jobs pass;
site/seed/Compare jobs are explicitly skipped in this ordinary fleet mode.
The selected immutable action is7a6, separately from the carrier/current source
and936native producer owner. Full captured-input native replay reproduces the
canonical fleet bytes exactly. Hosted/local executable receipts remain distinct.
Actual consumer export/intake/publication/live acceptance remains separately
owned; this upload does not establish complete Pace31/Relay153 adoption.
