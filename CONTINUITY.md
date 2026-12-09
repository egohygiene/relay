---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-09T10:52:16.678775+00:00'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Qualify a proposed official anonymous Git public-access proof plus exact public REST metadata, preserving
    source, privacy and consumer publication boundaries under existing budgets.
  includes:
  - Anonymous negotiated v2 and actual nonzero HEAD read, then exact public REST identity before inventories and
    before output; optional token never reaches Git.
  - Shared unchanged global budgets with complete final-proof reservation, unchanged public-only anonymous releases
    and fixed closed diagnostics.
  - Reachable public functional component, forty focused controls, preserved synthetic base outputs, one actual
    Git-only probe and a proposed local ADR.
  excludes: &id001
  - Actual new-owner hosted capture, whole-success retained Identity pair, genuine Compare/fleet admission and served
    bytes remain pending; failed producers are ineligible.
  - The actual probe covers anonymous negotiated Git only and explicitly stops before REST metadata; it is not a
    complete public admission or workflow.
  - No schema, normalizer, owner, status model, release scope, authority, TTL or global budget is widened. Anonymous
    release quota may still yield typed unavailable evidence.
  - Broader suites, eight existing package findings, full native legacy ADR migration, release, restore and human
    disposition remain separate.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - ARCHITECTURE.md
  - SYSTEM.md
  - DECISIONS.md
  - ROADMAP.md
  - actions/repository-intelligence-github-sources/action.yml
  - actions/repository-intelligence-github-sources/scripts/capture_github_sources.py
  - actions/repository-intelligence-github-sources/README.md
  - tests/test_repository_github_public_proof.py
  - tests/fixtures/github-public-proof/base-1bc-capture.json
  - docs/decisions/policy-reference.json
  - docs/decisions/ADR-0012-prove-public-access-with-anonymous-git.md
  - docs/evidence/github-public-proof-2026-12-09.json
work:
  objective: Review and adopt one coherent immutable public-capture transport that proves actual anonymous access
    and exact public identity while preserving all downstream acceptance gates.
  success_conditions:
  - Both fences require actual bounded negotiated Git HEAD read and exact public metadata; capabilities-only, zero/missing
    HEAD, private/unknown/wrong identity, redirects and malformed data deny.
  - All Git and REST requests share 128 requests, 2-MiB API response, 32-MiB total and 240 seconds; final proof
    reserves three requests,45 seconds,2 MiB plus16 KiB.
  - Forty focused controls pass; unchanged inventory/plan bytes and original receipt semantics survive. Four additional
    Git reads and existing source self-checksum are explicit provenance changes.
  - ADR-0012 remains proposed with null approval. Actual hosted and eligible producer evidence is required separately
    before baseline/lease selection.
  active_issue:
    provider: github
    id: egohygiene/relay#207
    url: https://github.com/egohygiene/relay/issues/207
  next:
    kind: action
    id: review-composite-public-proof-and-adopt-exact-owner
    description: Review the complete PR208 source/ADR/continuity, merge through root, coherently adopt the resulting
      immutable Relay owner in Identity, then qualify a new actual complete producer and exact native snapshot.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/207
    - https://github.com/egohygiene/relay/pull/208
    - https://github.com/egohygiene/identity/issues/98
    depends_on: []
state:
  base:
    revision: 1bcf84f5f9553de60eaa6ac8702bb3ec4cab5715
    ref: refs/heads/main
    verified_at: '2026-12-09T10:52:16.678775+00:00'
  candidate:
    branch: fix/207-anonymous-git-public-proof-20261209
    revision: null
    pull_request:
      provider: github
      id: egohygiene/relay#208
      url: https://github.com/egohygiene/relay/pull/208
    handoff_state: ready-for-review
  live:
    status: partial
    observed_at: '2026-12-09T10:52:16.678775+00:00'
    default_branch_revision: 1bcf84f5f9553de60eaa6ac8702bb3ec4cab5715
    issue_state: open
    pull_request_state: draft
    notes: Root supplied current main1bc, issue207 and draftPR208; reachable public functional C0=2caa05bf93485f5b48a99d1c6f744df96b2f2dc0
      was fetched and its tree verified. No independent fresh default-branch API read or hosted run is supplied
      by this source phase. Final documentation self revision remains null.
  parallel_changes:
  - provider: github
    id: egohygiene/identity#98
    url: https://github.com/egohygiene/identity/issues/98
  - provider: github
    id: egohygiene/identity#192
    url: https://github.com/egohygiene/identity/pull/192
  - provider: github
    id: egohygiene/relay#152
    url: https://github.com/egohygiene/relay/issues/152
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
review:
  status: partial
  reviewed_at: '2026-12-09T10:52:16.678775+00:00'
  reviewed_by: Codex
  evidence:
  - command: python3 -m unittest discover -s tests -p 'test_repository_github_*.py'
    outcome: passed
    observed_at: '2026-12-09T10:52:16.678775+00:00'
    notes: 40 controls:18 new protocol/privacy/budget/source/golden,14 unchanged pager and8 closed diagnostic. Independent
      peer repeats and extra denial/ID/final-fence controls are clear.
  - command: Public functional tree and complete source/resource closure
    outcome: passed
    observed_at: '2026-12-09T10:52:16.678775+00:00'
    notes: Actual public2caa tree5f232 equals the frozen reviewed source;20 existing functions/classes outside Client
      retain exact AST/source, all602 other preexisting blobs and178 active membership are preserved. Token description
      alone changes action metadata.
  - command: One actual negotiated anonymous Git-only production-function probe
    outcome: passed
    observed_at: '2026-12-09T10:44:58.728704+00:00'
    notes: GETcapabilities and POSTread-only ls-refs nonzero HEAD pass:2 requests,245 response bytes,0.581 seconds.
      No Auth/Cookie/redirect/TLS waiver/raw refs; explicitly stopped before REST metadata,0 API requests.
  - command: Synthetic immutable-base golden capture replay
    outcome: passed
    observed_at: '2026-12-09T10:52:16.678775+00:00'
    notes: All source inventory/plan file hashes equal exact1bc base; receipt changes only four added Git requests
      and the existing script self-checksum. Source clock, schemas, status and public-only release mappings remain
      exact.
  - command: Pinned Hygiene ADR schema/helper, anatomy and canonical index checks
    outcome: passed
    observed_at: '2026-12-09T10:52:16.678775+00:00'
    notes: ADR-0012 metadata passes exacta05b helper/schema725a real formats; seven sections,index twelve unique
      IDs and related references pass. Proposed/null approval; all old records unchanged. Full native legacy migration
      is not claimed.
  - command: Strict a725 continuity schema/real formats, three negative controls, twelve headings, budgets, links
      and whitespace
    outcome: passed
    observed_at: '2026-12-09T10:52:16.678775+00:00'
    notes: Invalid Gregorian date-time, URI and unknown reference-key controls reject. Containing self revision
      remains null; all source links name actual public C0.
  - command: Actual hosted new-owner producer, retained pair and live adoption
    outcome: not-run
    observed_at: '2026-12-09T10:52:16.678775+00:00'
    notes: Root owns provider operations. Existing failed producers are ineligible; actual capture, whole success,
      exact snapshot/lease, later compatible Compare and recovery are separate.
  environment_limitations: *id001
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

# Relay composite public-access proof

## Purpose and precedence

User/runtime, scoped instructions, verified source/tracker facts and canonical owners outrank this handoff. Relay owns bounded transport, siblings own normalized meaning and consumers own publication. Proposed ADR-0012 changes no accepted human disposition.

## Resume protocol

Read the capture action, closed diagnostics, public-proof tests, proposed ADR and dated proof. Recheck mutable main/PR state and exact consumer owner before execution. Preserve original failed producer outcomes and source clocks.

## Current objective and success conditions

Require anonymous negotiated Git access plus exact public REST identity on both sides of collection. Keep no raw Git topology, no credentials on Git, no redirects or TLS exception and no source-identity substitution. Stay inside unchanged global budgets and complete final-proof reservation.

## State snapshot

Root identifies main `1bcf84f5f9553de60eaa6ac8702bb3ec4cab5715`, issue #207 and draft PR #208. Public functional source `2caa05bf93485f5b48a99d1c6f744df96b2f2dc0` is fetched and tree-equal to the reviewed component. This final documentation revision has no self identifier; fresh independent main/API and hosted acceptance are not claimed.

## Completed and material changes

Each public fence negotiates anonymous Git v2, requires an actual nonzero HEAD read and then exact public REST metadata. Optional token use is confined to eligible fixed API reads. HEAD is discarded and never compared to the represented source. Unknown/private identity, malformed/empty/capability-only responses and redirects refuse.

Git and REST share existing caps; final admission reserves three requests,45 seconds and2 MiB plus16 KiB. Public-only releases/ref/assets remain anonymous and can truthfully be unavailable. The same receipt fields retain their meaning; four Git requests and the existing source self-checksum are explicit provenance differences.

## Validation and review evidence

The [dated source proof](docs/evidence/github-public-proof-2026-12-09.json) records forty focused controls, exact synthetic base output preservation and the actual Git-only probe at its original clock. Twenty other functions/classes and602 other existing blobs remain exact; action metadata changes only the truthful token description. Independent functional/security/resource review is clear.

[ADR-0012](docs/decisions/ADR-0012-prove-public-access-with-anonymous-git.md) passes pinned owner metadata/schema, anatomy and index checks and stays proposed with null approval. Full native legacy migration is outside this check. Strict continuity formats/negative controls, twelve headings, budgets, links and whitespace are required before handoff.

## Blockers, risks, unknowns, and deferred work

Actual new-owner hosted capture and eligible retention remain pending. Git service outage still denies capture; stronger reservation can reduce coverage, and anonymous releases may remain unavailable. Earlier generic failures retain unknown finer causes. Broader suites, eight existing package findings, release/platform/restore and decision acceptance stay separate.

## Next dependency-ready work

Root reviews and merges the full source/ADR/docs, then adopts one resulting immutable owner coherently in Identity's existing publisher. Qualify the actual complete producer and native artifact before any baseline selection. Genuine later consumer snapshots, Compare/fleet intake and served-byte proof remain distinct.

## Parallel changes and reconciliation

Identity PR #192 supplies a separately reviewed trusted-push carrier and is awaiting the actual owner. Relay #152/#153 retain Compare/fleet gates. Peers independently review protocol/privacy and complete resource closure. Root alone owns provider writes, publication and dispatch; this local source phase performs none.

## Privacy and redaction

Only public identities, hashes, finite codes, counts and clocks are retained. Git refs/object IDs, provider bodies/headers, tokens, private paths and conversation text stay absent. Synthetic fixtures are explicitly local provider mocks and supply no actual workflow evidence.

## Handoff update protocol

Refresh after actual evidence changes, preserving original source/provider clocks and failed outcomes. Use actual reachable source refs and keep artifact, whole-producer, native, publication and human disposition separate. Validate strict schema/formats, three negatives, twelve headings, links and budgets; containing self revision stays null.

## Compaction and supersession

Git and dated records retain previous stages. Decision operation: create proposed ADR-0012 under the unchanged a05b policy; protocol/privacy impact warrants the record. No new organization policy, schema, owner, deployer, registry or human lifecycle state is introduced.
