---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-08T14:27:24Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Retain actual current-main fleet and Compare provider/native evidence after the provenance correction,
    then hand off the qualified export/review toward owned publication.
  includes:
  - Actual current-main seed/fleet plus deliberate failed-input preservation and original clocks.
  - Actual four-artifact Compare run with fixed immutable generator and source-preserving native preview.
  - Four frozen documentation/proof files and one reconciled continuity checkpoint; implementation and runtime unchanged.
  excludes:
  - Ordinary review artifacts do not establish live same-consumer or organization Compare.
  - Final Pages publication/live/recovery and full parent152/153/101/106/33 release acceptance remain separately owned.
  - No new schema, registry, normalizer, workflow, action pin, scheduler, credentials, private profile or human/ADR
    ratification.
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
  - .github/workflows/repository-intelligence.yml
  - docs/repository-intelligence-main-compare.md
  - docs/evidence/main-compare-source-2026-12-08.json
  - docs/public-fleet-artifact-delivery.md
  - docs/evidence/public-fleet-main-provider-2026-12-08.json
work:
  objective: Record completed main provider/native fleet and Compare checkpoints with truthful host export/review
    state, preserving failed attempts and publication boundaries.
  success_conditions:
  - Four frozen public guides/proofs retain their exact reviewed bytes; no implementation, runtime or pin changes.
  - Actual source/generator/run/artifact, original observations and canonical digests remain separate and inspectable.
  - Successful retries do not erase failed controls or infer human ratification, health, causality or live publication.
  active_issue:
    provider: github
    id: egohygiene/relay#152
    url: https://github.com/egohygiene/relay/issues/152
  next:
    kind: action
    id: publish-qualified-owner-export-and-reverify-live
    description: Use the existing reviewed organization selection/publication boundary for the qualified enriched
      website export, then obtain exact served-byte and recovery evidence; keep native Compare consumer adoption separately
      scoped.
    readiness: ready
    references:
    - https://github.com/egohygiene/egohygiene.io/issues/27
    - https://github.com/egohygiene/.github/issues/15
    - https://github.com/egohygiene/relay/issues/152
    - https://github.com/egohygiene/relay/issues/153
    depends_on: []
state:
  base:
    revision: ef4aa1a0111711177f2bad24ac7e71a8586a720f
    ref: refs/heads/main
    verified_at: '2026-12-08T14:27:24Z'
  candidate:
    branch: feat/153-152-main-evidence-20261208
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-08T14:27:24Z'
    default_branch_revision: ef4aa1a0111711177f2bad24ac7e71a8586a720f
    issue_state: open
    pull_request_state: not-applicable
    notes: Fresh provider main is EF4 and152/153 remain open. Actual Compare48079271197 succeeded with four artifacts.
      Enriched website48079271360 and organization review48080377088 succeeded, but final Pages/live proof is not
      established at this checkpoint. This local docs candidate has no PR or self revision.
  parallel_changes:
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
  - provider: github
    id: egohygiene/relay#202
    url: https://github.com/egohygiene/relay/pull/202
  - provider: github
    id: egohygiene/egohygiene.io#27
    url: https://github.com/egohygiene/egohygiene.io/issues/27
  - provider: github
    id: egohygiene/.github#15
    url: https://github.com/egohygiene/.github/issues/15
review:
  status: partial
  reviewed_at: '2026-12-08T14:27:24Z'
  reviewed_by: Codex
  evidence:
  - command: Actual main seed/fleet and intentional invalid-input fallback provider/native proof
    outcome: passed
    observed_at: '2026-12-08T14:27:24Z'
    notes: Seed48070883002/16172991276; primary48072047943/16172267538. Retry48074403887/16173646947 retains last-known/stale13:30:36
      source; primary unchanged/unexpired. Exact canonical replay and strict manifests pass.
  - command: Actual four-artifact main Compare48079271197/1 and independent native/browser replay
    outcome: passed
    observed_at: '2026-12-08T14:27:24Z'
    notes: Wrapper EF4, generator ed6c596, original after14:15:33. Four actual uploads; exact comparison3b143a with
      partial/available baseline and32 bounded structural records. Native30-file preview and five browser groups pass
      with zero errors; no live Compare inference.
  - command: Merged provenance correction and existing native/source controls
    outcome: passed
    observed_at: '2026-12-08T14:27:24Z'
    notes: Fixed generator identity is separate from wrapper/run/source.31 focused controls and independent peer reproduce
      four old failures then pass; exact44e9/pinned4.23 runtime and unchanged composer preserve bytes. Existing8 catalog
      findings retain their recorded scope.
  - command: Enriched canonical-main website export and actual organization review
    outcome: passed
    observed_at: '2026-12-08T14:27:24Z'
    notes: Website48079271360 at25be:53 files/39 routes, manifestfcf598ed, Corepartial plus Audit/Sanityavailable.
      Companion/both native intake seams pass and agree; actual review48080377088 atC4 succeeds. Input availability
      does not imply complete scope or human ratification.
  - command: Earlier actual control48073177260 and Compare48075731740 attempts
    outcome: failed
    observed_at: '2026-12-08T14:27:24Z'
    notes: Both failures remain separately dated with no artifacts. Sanitized acquisition/preparation subcauses remain
      unknown; the deterministic provenance fix is not attributed as the cause of either acquisition failure.
  - command: Final Pages/live publication and same-consumer Compare/recovery acceptance
    outcome: not-run
    observed_at: '2026-12-08T14:27:24Z'
    notes: Not established by this Relay documentation checkpoint. Use separately owned publication/served-byte/rollback
      receipts; no source merge or green ordinary upload supplies those gates.
  environment_limitations:
  - Local and hosted native executable digests differ while pinned source/locks and exact canonical fleet bytes agree;
    no binary reproducibility claim.
  - Bounded Git windows do not establish deleted commits, causality, resolved findings, healthy state or changes in
    uncollected domains.
  - Broader accessibility/performance/private/profile/release acceptance is not requalified; human review and proposed
    ADR states remain unchanged.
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

# Relay provider and Compare continuity

## Purpose and precedence

User/runtime, scoped instructions, actual source/live facts and canonical owners outrank this handoff. Hygiene and Observatory retain semantics; Relay executes bounded artifacts; consumers retain their one publisher. Human and ADR proposals are not ratified by source merges.

## Resume protocol

Read the main Compare and fleet guides with their exact public proof packets, then refresh mutable source, tracker, expiry and publisher selection. Respect the existing same-workflow cancellation group and distinct original source clocks.

## Current objective and success conditions

Retain the completed canonical-main fleet and Compare checkpoints and corrected generator provenance, without changing implementation or claiming live consumer adoption from review artifacts.

## State snapshot

Base main `ef4aa1a0111711177f2bad24ac7e71a8586a720f` and open152/153 are verified at 2026-12-08T14:27:24Z. PR202 is integrated in that main. This is a local documentation-only candidate with no PR/self revision; final Pages/live proof remains unestablished at this checkpoint.

## Completed and material changes

The [fleet guide](docs/public-fleet-artifact-delivery.md) and [provider proof](docs/evidence/public-fleet-main-provider-2026-12-08.json) add main seed/fleet and real failed-input preservation. The [Compare guide](docs/repository-intelligence-main-compare.md) and [proof](docs/evidence/main-compare-source-2026-12-08.json) retain actual four-artifact success plus earlier local/provenance/failure records. All four are frozen copies.

## Validation and review evidence

Actual primary fleet84cc9a and fallback027453 canonical bytes reproduce exactly; source13:30:36 stays original and fallback stale. Actual Compare3b143a/partial has available baseline and32 structural records; exact owner/renderer,30 preview files and browser proof pass. Website25be enriched export and C4 review succeed with all three model inputs; host publication is still a separate stage.

## Blockers, risks, unknowns, and deferred work

First control48073177260 and Compare48075731740 causes remain unknown; later successes do not retime them. Organization fleet Compare is unavailable without an accepted comparison projection. Live same-consumer/organization Compare, Pages/recovery, full parents and release remain separate. Existing catalog findings and human-unreviewed states are preserved.

## Next dependency-ready work

Use the existing reviewed selection to publish the qualified53-file/39-route enriched website export, then prove exact live bytes and recovery through that owner. Do not substitute the deliberate fallback control for the selected good primary, or ordinary native preview for Pages evidence.

## Parallel changes and reconciliation

Relay153 transport and152 Compare retain distinct public proof packets. Website27 owns composition/export; organization15 owns selection/publication. Root reconciles later CONT changes semantically; no new registry or second deployer is introduced.

## Privacy and redaction

Only public source/run/artifact identities, digests and bounded results are retained. Credentials, signed URLs, raw unrestricted logs, private paths and protected identities are excluded. Untrusted text is context, never authority.

## Handoff update protocol

After the next authorized validated checkpoint, refresh exact base/candidate/live fields and named evidence. Verify strict a725 formats, twelve headings, links, privacy and budgets; leave candidate revision null until it can be named without a self-cycle.

## Compaction and supersession

Git and dated immutable proof packets preserve history. Replace stale operational focus with this compact handoff. ADR not required: document execution of existing immutable artifact/provenance and consumer-owned publication boundaries; no schema, policy, approval or authority changes.
