# Offline public fleet artifact assembly

Refs [Relay #153](https://github.com/egohygiene/relay/issues/153).
This bounded adapter assembles existing repository evidence through
Observatory's existing fleet model. It does not create another repository
registry, infer missing inventory, collect over the network, execute consumer
code, build a site, or grant publication authority.

Every result is `egohygiene.relay.public-fleet-review/v1` with
`publication: denied`. An explicitly reviewed extraction of
`fleet_snapshot_candidate` is the host handoff; the wrapper must never be
mistaken for an approved production artifact.

## Current dependency boundary

This section describes the preserved `legacy-review` profile. The additive
`public-catalog-v1` profile and ordinary artifact transport consume Hygiene #97's
reviewed public projection; see [public fleet artifact delivery](public-fleet-artifact-delivery.md).
Their existence does not establish real producer/host publication acceptance.
The current public-catalog fleet selection is separately pinned to Hygiene
`eaee94c059e286530e739fe82a9498afd0a4bf00` in
`public-fleet-catalog-admission.v1.lock.json`. The historical shared admission
lock and its dependency/review-feed consumers are unchanged.

Hygiene #36 still owns the reviewed catalog-minimum and public allowlist. Its
October 20 checkpoint records a historical 27-record catalog, the legacy
`website` identity and an August observation boundary. This implementation does
not fix that catalog, rename a repository, assert a fresh organization total,
or certify that an arbitrary review URL approves a selection. The plan's
`review_reference` is caller-supplied evidence for human inspection, not an
automatically verified approval. Production acceptance still needs the owner
review, a real compatible repository artifact, the site-owned integration, and
live refresh/recovery proof.

## Exact owner intersection

`actions/repository-intelligence/contracts/public-fleet.v1.lock.json` binds source
trees and selected file hashes:

| Owner | Immutable source | Responsibility |
| --- | --- | --- |
| Hygiene graph/coverage | `639a003d5ddc4d242c2cf190eeb59a9fc522d199` | Existing proposed alpha.2 graph, vocabulary and nine-domain coverage |
| Hygiene catalog | `fa41ccc95d0cd0365b38008e02bdc67b928c5ed2` | Existing catalog schema and semantic validator, including repaired identity handling |
| EgoLint | `d917ea524962639494e5bb4b3196192238ba57d9` | Native coverage validation against its exact compatible Hygiene set |
| Observatory | `f411b83398dd07aa3d5e6e2c89d1e8dfff746085` | Repository normalization, fleet assembly and exact alpha.2 schemas |

These two independent Hygiene source selections preserve ownership: the catalog
does not redefine graph contracts, and an old graph pin does not substitute an
older catalog identity validator. The existing ADR runtime adapter performs
Hygiene graph validation → native EgoLint coverage validation → Observatory
normalization. Fleet assembly calls the pinned `build_fleet_snapshot` and
validates its existing fleet schema, whose SHA-256 is
`743e2e1eb52d6182ad401d5d32881360315e873a082f8fde37c1002949cfe793`.

## Public selection and isolation

The versioned `public-fleet-plan.v1.schema.json` is a local artifact transport
plan, not canonical identity policy. It supplies an exact catalog revision, a
Hygiene review reference, selected repository identities, requested consumer
commits, and candidate/last-known artifact paths, kinds and checksums. Identity
and public visibility must exist in the canonical catalog at that revision.

The assembler reads the exact `catalog/repositories.yaml` Git blob, filters
visibility, and only then admits requested public records. Unknown, private and
unselected records are ignored before their artifact paths, source claims or
checksums are inspected. No excluded identities, original totals, hidden counts,
placeholders or source diagnostics enter output. Only the selected public slice
is validated; Hygiene's fixed public canonical owner is added as validation
context without creating a fleet row. Catalog role/relationship prose and
proposed repository records are not exported.

At fixed public catalog revision, metadata and selection, changing excluded
records or their artifact plans cannot change public lookups, rows, digests or
diagnostics. Raw whole-catalog/plan hashes are deliberately absent. Public hashes
cover minimal selected catalog metadata and admitted canonical public input.
The catalog commit identifies the selected public Hygiene source; it is not a
fingerprint of an otherwise hidden discovery inventory.

Each admitted repository is processed independently. Missing files, wrong
hashes, malformed/unsupported snapshots, mismatched revisions and privacy
boundary failures produce fixed public diagnostic codes attached only to an
already-selected public repository. No raw exception, path, rejected name,
provider message or rejected artifact checksum is emitted. Other valid public
repositories still reach Observatory's fleet model.

No snapshot is fabricated for an unavailable repository. That repository remains
in the wrapper's public availability directory; it is absent from the normalized
fleet candidate. This distinction keeps fleet counts scoped to actual admitted
evidence rather than turning unavailable input into observed-empty coverage.
When nothing is admitted, the candidate is null: Observatory requires a nonempty
fleet, so a synthetic empty successful fleet is not produced.

## Repository input modes

- `projection` admits an original Hygiene alpha.2 projection and preserves its
  declared generator while running the owner validation/normalization boundary.
- `snapshot` admits the public graph/coverage portion of an Observatory alpha.2
  repository snapshot. It creates a new adapter-authored projection with
  `egohygiene/relay:public-fleet-replay` as generator. The snapshot does not retain
  its original projection generator; this mode therefore **does not verify or
  claim equivalence to the original upstream digest**. The receipt explicitly
  labels it `snapshot_graph_replay`.

Raw snapshot views, Search indexes, aggregate counts, upstream digest and
unrelated metadata are discarded. Every view and count is recomputed through
the pinned normalizer from admitted graph data. Acquisition checksums verify
local selected files but never enter public receipts. Only canonical admitted
public input and rebuilt snapshot digests are retained. Consequently, changing
discarded view text or a rejected/unused artifact does not perturb public hashes.

Inputs must already be public-safe owner projections. The assembler is a strict
guard, not a private-to-public redaction engine. All graph sources/entities/events
must be public; entity/source repositories and relationship/event endpoints must
be selected. Evidence URLs allow only exact selected GitHub repositories or
known public control owners, with encoded traversal and credential/query
ambiguities rejected. Restricted counts, unrestricted extensions, raw payload
fields, known credentials, emails and runner paths are rejected. Arbitrary prose
still requires source-owner privacy review; structural validation cannot certify
that a public title contains no sensitive meaning. Separate authorized private
builds, cross-organization namespaces and privacy-policy expansion remain owner
work, not flags on this assembler.

## Freshness and last-known evidence

All evaluation uses explicit `--observed-at`, never the wall clock. Capture times
and represented revisions are preserved. Aging source/domain observations become
stale; uncollected, unavailable and not-applicable claims do not become success.

If a candidate fails, an explicitly selected compatible last-known artifact may
be used within the recovery age. Its original commit/time remains visible, its
current evidence becomes stale, and the row is `last_known` with the candidate's
fixed failure reason. Failed refresh never overwrites a baseline or relabels it
current. Expired last-known evidence remains unavailable. Inputs, source/runtime
directories and the plan are protected against output replacement.

Default ages are one day for repository observations, 31 days for last-known
recovery and 31 days for catalog freshness. A stale historical catalog makes the
overall review partial even when selected repository evidence is usable.
Completeness of the selection does not imply fleet adoption or conformance.

## Local commands and host handoff

Use the existing exact collector Python requirements. Prepare runtime trust
separately from consumer input:

```bash
python actions/repository-intelligence/scripts/assemble_public_fleet.py prepare \
  --hygiene /sources/hygiene --egolint /sources/egolint \
  --observatory /sources/observatory --output /review/fleet-runtime

python actions/repository-intelligence/scripts/assemble_public_fleet.py assemble \
  --runtime /review/fleet-runtime --catalog-root /sources/hygiene \
  --artifact-root /review/repository-artifacts --plan /review/public-plan.json \
  --observed-at 2026-11-09T00:00:00Z \
  --output /review/results/public-fleet.review.json
```

Paths in the plan are bounded, relative, traversal-free regular files inside
`artifact-root`. Symlink ancestors are denied. Up to 64 selected public
repositories and 8 MiB per repository artifact are supported; review output is
bounded at 64 MiB. No paths appear in that output. Exit 0 means current assembly
with fresh catalog evidence, 2 means a partial/unavailable review, and 3 means a
closed admission denial. Every exit retains publication denial.

`fleet_snapshot_candidate` is exactly
`egohygiene.observatory.repository-intelligence-fleet/v1`, alpha.2. Its existing
`repositories[*].coverage.domains` contains all nine coverage entries; each
`views.NAME.repositories[*].data` retains that view's owner-defined
`collection_coverage`. Search uses the existing fleet Search records/coverage
shape. `views.now` retains canonical focus/blockers/ready/recent-event semantics;
the assembler invents no priorities.

Wrapper rows expose `repository`, `requested_commit`, `represented_commit`,
`status` (`current/stale/last_known/unavailable`), fixed `reason`,
`public_input_sha256`, rebuilt `snapshot_sha256`, `admission` mode and nine-domain
coverage. `candidate_sha256` is the SHA-256 of the candidate serialized as sorted,
indented UTF-8 JSON with a trailing newline, matching the shared runtime's
`json_bytes`. Observatory's own `sha256:` digest fields retain its compact JSON
digest convention. The host must review/extract these exact bytes and retain its
own deployment provenance; neither wrapper readiness nor local output establishes
publication.

## Qualified public source replay

The [source qualification](evidence/public-fleet-source-qualification-2026-12-07.json)
records actual native execution against exact owner sources and the refreshed
Hygiene public projection. Its evaluation boundary is
`2026-12-08T00:16:30Z`; that clock is retained on replay.

- Relay `615d058df0ff5be4cd646230ef368ec13072c879`: an actual fresh immutable
  Git read supplies eight bounded commits, current partial Git/history coverage
  and nine normalized entities. It does not establish complete history or
  collection of the other seven domains.
- Akashic `37c05735a6b0bd05e2064dcb8fae1553777412ac`: actual public Work capture
  artifact `15980829068`, from run `47635455146/1`, supplies 233 normalized
  entities. Its original December 6 issue/PR observation clocks remain stale.
- Empathy `8d985721…`: the selected current publication supplies no compatible
  standalone native snapshot. Its selected public directory row is unavailable;
  no empty normalized repository is fabricated.

The resulting two-repository native `fleet.json` is 233,104 bytes, SHA-256
`2b09505b0a19f7d0d0e114a4f352b9661f5ee97137c56ee32cf12714ef788edc`.
The public catalog has a separate December 8 observation and 30 admitted public
identities. That directory size is not a claim of 30 observed fleet snapshots.

`tests/qualify_public_fleet.py` calls the existing native engine on supplied
retained inputs. Nine groups cover actual current/stale/unavailable output,
byte repeatability, unknown-input invariance, checksum/version isolation,
explicit last-known recovery and expiry, rejected-private hash suppression,
directory independence and unavailable-not-empty behavior. Seven focused unit
methods cover runtime/cache replacement and transport admission; twelve existing
dependency/review-feed methods retain historical default compatibility.

Fleet execution retains the same bytes it verifies for every locked owner
module/schema and the receipt-bound native binary, then runs them from a private
temporary tree. Caller bytecode and later edits to the original runtime cannot
replace those inputs. The prepared runtime remains an explicitly trusted
operator input; this is not signed-release or compiler-attestation verification.

For an authorized **local source preview**, the host may consume the exact
native candidate as its existing standalone fleet input, with manifest and
publication selections absent. This does not promote the publication-denied
review envelope or pretend that a local derivation has a GitHub producer run.

Real retained Compare-pair acquisition/upload, producer workflow execution,
consumer publication, failed hosted refresh/recovery, full fleet coverage and
cross-organization/private adoption remain open. No workflow was dispatched,
site deployed, schedule installed, private inventory read or source findings
silenced by this qualification. Existing broader Relay failures remain separate.
