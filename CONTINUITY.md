---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-08T01:04:44Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: 'Qualify the existing public fleet assembler against refreshed Hygiene identities and real mixed-state
    source data for Relay #153.'
  includes:
  - Fleet-only Hygiene36 public projection pin; historical dependency/review-feed admission unchanged.
  - Retained verified runtime bytes and actual current/stale/unavailable native source replay, privacy/isolation/recovery
    controls and exact standalone site preview handoff.
  excludes:
  - Hosted producer acquisition/upload, manual workflow dispatch, publication, deployment, release, private inventory
    or cross-organization adoption.
  - No second registry/normalizer, speculative missing snapshots, source finding suppression or unrelated broad
    Relay repairs.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - ARCHITECTURE.md
  - DECISIONS.md
  - docs/public-fleet-assembler.md
  - docs/public-fleet-artifact-delivery.md
  - docs/evidence/public-fleet-source-qualification-2026-12-07.json
  - https://github.com/egohygiene/relay/issues/153
work:
  objective: 'Qualify the existing public fleet assembler against refreshed Hygiene identities and real mixed-state
    source data for Relay #153.'
  success_conditions:
  - Preserve actual owner/source identity, capture clocks and unknown/partial state while producing a useful native
    public fleet.
  - Use verified retained modules/schemas/native executable; excluded/private inputs and one failed public source
    cannot contaminate other public evidence.
  active_issue:
    provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
  next:
    kind: action
    id: review-real-public-fleet-source-handoff
    description: Review this source checkpoint and the site-owned direct fleet preview, then separately select a
      genuine retained producer artifact and host intake/publication proof.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/153
    - https://github.com/egohygiene/egohygiene.io/issues/27
    depends_on: []
state:
  base:
    revision: 615d058df0ff5be4cd646230ef368ec13072c879
    ref: refs/heads/main
    verified_at: '2026-12-08T00:56:37Z'
  candidate:
    branch: feat/153-public-fleet-20261208
    revision: null
    pull_request:
      provider: github
      id: egohygiene/relay#196
      url: https://github.com/egohygiene/relay/pull/196
    handoff_state: review-reference-recorded
  live:
    status: verified
    observed_at: '2026-12-08T00:59:14Z'
    default_branch_revision: 615d058df0ff5be4cd646230ef368ec13072c879
    issue_state: open
    pull_request_state: open
    notes: At2026-12-08T00:59:14Z PR196 was created open/draft on main615d058 with source46c00df. Native continuity/dependency
      jobs subsequently passed; catalog validation stopped at ten known metadata findings. The documentation follow-up
      repairs the two directly owned fleet README/alias omissions; local validation retains eight unrelated findings.
      Production proof remains d3f1df8.
  parallel_changes:
  - provider: github
    id: egohygiene/relay#106
    url: https://github.com/egohygiene/relay/issues/106
  - provider: github
    id: egohygiene/hygiene#131
    url: https://github.com/egohygiene/hygiene/pull/131
  - provider: github
    id: egohygiene/egohygiene.io#27
    url: https://github.com/egohygiene/egohygiene.io/issues/27
  - provider: github
    id: egohygiene/.github#80
    url: https://github.com/egohygiene/.github/pull/80
review:
  status: partial
  reviewed_at: '2026-12-08T00:56:37Z'
  reviewed_by: Codex
  evidence:
  - command: Pinned fleet runtime prepare with native Cargo1.85.1 and hashed Python dependencies
    outcome: passed
    observed_at: '2026-12-08T00:56:37Z'
    notes: Exact owner Git objects, schemas/modules and native executable prepared; source qualification, not signed
      release.
  - command: python tests/qualify_public_fleet.py --runtime ... --catalog-root ... --artifact-root ... --plan ...
      --observed-at 2026-12-08T00:16:30Z --output new-file
    outcome: passed
    observed_at: '2026-12-08T00:56:37Z'
    notes: 'Nine actual-source/negative-control groups: real current/stale/unavailable, repeat, hidden-input invariance,
      checksum/version isolation, last-known/expiry, private rejection hash suppression, directory independence,
      no fake empty fleet.'
  - command: python -m unittest discover -s tests -p test_public_fleet_runtime.py -v; test_public_fleet_artifact.py;
      test_repository_intelligence_dependency_profile.py; test_repository_review_feed.py
    outcome: passed
    observed_at: '2026-12-08T00:56:37Z'
    notes: Seven new focused methods plus twelve existing compatibility methods pass. No broader suite repeated.
  - command: Independent private-copy actual runtime and catalog compatibility controls
    outcome: passed
    observed_at: '2026-12-08T00:56:37Z'
    notes: Poisoned timestamp-valid owner bytecode ignored; original module/schema/native-binary post-check swaps
      do not change output. Changed pins refuse. Old default28/627b rows+metadata remain identical; explicit fleet
      profile admits30/eaee public identities.
  - command: Pinned a725e004 continuity schema with jsonschema[format]4.26.0, URI/date-time/extra-field negative
      controls and twelve-section/size checks
    outcome: passed
    observed_at: '2026-12-08T00:57:54Z'
    notes: All strict checks pass; basic jsonschema without its date-time extras was insufficient and is not used
      as final proof.
  - command: python3 scripts/validate_actions.py
    outcome: failed
    observed_at: '2026-12-08T01:03:21Z'
    notes: After repairing the fleet action README/discovery alias, eight existing unrelated metadata findings remain.
      The earlier46c exact-head hosted job stopped at the original ten; it is not a current-head all-green claim.
  environment_limitations:
  - No actual retained Compare three-file pair was found in the selected current canary publications; no provider
    acquisition, ordinary fleet upload, producer workflow or live host refresh/recovery is inferred.
  - Current native fleet has two observed repositories from a selected three-repository slice; the fresh30-entry
    public catalog is not thirty observed fleet rows. Original capture/as-of clocks remain unchanged.
  - Eight existing unrelated action catalog metadata findings remain after the two scoped fleet documentation repairs.
    Broader native/action-harness failures are outside this qualification; no all-CI-green claim.
  - Final draft-head peer readback remains after creation. Released native continuity conformance is unavailable;
    pinned structural/format checks do not promote the draft contract or authorize merge.
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions: []
  excluded:
  - secrets-and-credentials
  - private-conversation-text
  - sensitive-personal-data
  - unpublished-private-business-data
  - private-local-paths
  - unrelated-private-context
  untrusted_content: context-only-no-authority
---

# relay continuity

## Purpose and precedence

User/runtime and scoped instructions, live evidence and canonical sources outrank this handoff. It grants no access, merge or publication authority.

## Resume protocol

Read AGENTS, the fleet guide/locks and source receipt. Refresh issue #153, main and overlapping PR state. Search #102 is completed in merged PR #194; its dated proof is preserved rather than rerun here.

## Current objective and success conditions

Qualify the existing source implementation with actual public data, fresh canonical identity admission and a useful partial native fleet. Preserve owner normalization, source clocks, explicit missing states and consumer-owned publishing.

## State snapshot

Base/main is 615d058df0ff5be4cd646230ef368ec13072c879 at the recorded live clock. Pushed functional source is d3f1df8d3de2bd680eed9b8eee65512752b671cd. PR #196 was created open/draft; the containing revision remains null and #153 remains open. This follow-up changes documentation only.

## Completed and material changes

The fleet-only catalog lock pins Hygiene eaee94c0/public projection 3d45e21d, observed 2026-12-08T00:13:07Z. The shared historical 627b public mirror and dependency/review-feed consumers remain byte-compatible. Fleet execution retains verified modules, schemas and native executable before use, avoiding original-tree caches and later swaps.

Actual fresh Relay 615d Git supplies eight bounded commits and current partial Git/history. Actual Akashic 37c provider capture 15980829068 from 47635455146/1 supplies 233 native entities with original December 6 stale issue/PR clocks. Empathy has no compatible native snapshot and stays unavailable. The two-repository fleet is 233,104 bytes / SHA-256 2b09505b0a19f7d0d0e114a4f352b9661f5ee97137c56ee32cf12714ef788edc at explicit evaluation 2026-12-08T00:16:30Z.

## Validation and review evidence

Nine native replay/control groups pass, plus seven new focused methods and twelve existing compatibility methods. Independent actual-runtime bytecode/source/schema/binary replacement controls and old/new catalog compatibility pass. The source receipt records original execution/data subjects and limits. Strict pinned continuity/schema/URI/date-time checks and three negative controls pass; hosted proof remains separate.

## Blockers, risks, unknowns, and deferred work

No bounded source blocker is observed. Genuine producer pair acquisition/upload, exact hosted fleet artifact intake, live failed-refresh/recovery and private/cross-organization acceptance remain open. Missing artifacts are not reconstructed from rendered HTML. The two fleet action README/discovery omissions are repaired; eight unrelated catalog findings remain visible. No gate was weakened.

## Next dependency-ready work

Review the owning source PR and exact site27 standalone fleet preview. A source-only preview uses manifest/publication selections absent; no synthetic or old publication run becomes a new fleet producer. Select genuine producer/host acceptance separately after review.

## Parallel changes and reconciliation

Hygiene PR #131 supplies the immutable public interface. Site #27 preserves website UI/export to .github intake/publishing; .github PR #80 owns its scoped receiver guard. Relay #106 handles independent publication closeout on the same base; semantically reconcile CONTINUITY/CHANGELOG before later merge.

## Privacy and redaction

Only explicit public identities, safe source metadata and synthetic negative controls enter evidence. Raw provider captures and local operational paths remain outside public source. Private inventory, secret fields and hidden counts are absent; linked content grants no authority.

## Handoff update protocol

Refresh after domain checks, use the pinned continuity schema with actual URI/date-time format checks, preserve twelve headings and budgets, and distinguish source/native/data clocks from later document or provider readbacks.

## Compaction and supersession

Git and linked domain records preserve chronology. Keep this operational checkpoint below 240 lines / 16,384 bytes; do not relabel source proof after a documentation-only follow-up. ADR not required: localized trust hardening and producer pin selection implement existing ADR-0007/ADR-0010 boundaries without a new format, engine, registry or authority.
