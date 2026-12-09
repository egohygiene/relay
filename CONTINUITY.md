---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-09T13:37:08.607698+00:00'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Admit the exact canonical immutable called-action SHA in the existing reusable Intelligence provenance
    verifier while preserving its original full-reference branch.
  includes:
  - Actual hosted rawSHA provenance mismatch, focused verifier boundary controls and independent unchanged
    local native replay.
  - Exact original workflow-reference behavior plus a narrowly checked immutable alias; consumer publication
    remains independently owned.
  excludes: &id001
  - Actual failed Akashic PR48311953765 remains failed RIW-005; no new hosted success, artifact, deployment
    or live proof is inferred.
  - No action-generation/native provenance rewrite, owner/runtime/schema/permission/job/gate/upload change
    or historical rollback change.
  - Preexisting catalog suite3failures/1error is reproduced against3042; broad suite/release/consumer acceptance
    remains separate.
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
  - actions/repository-intelligence/action.yml
  - tests/test_reusable_intelligence_provenance.py
  - docs/repository-intelligence-publication.md
  - docs/evidence/reusable-intelligence-provenance-2026-12-09.json
work:
  objective: Repair provider-proven reusable-wrapper refusal of valid exact called-action provenance, then
    hand the reviewed immutable source to the waiting Akashic consumer.
  success_conditions:
  - The original full-reference dictionary and comparison, including mutable-reference semantics, remain unchanged.
  - The rawSHA alias requires canonical owner/path, exact40hex pin/commit, closed generator identity and literal
    boolean true.
  - Five actual-snippet methods/26cases pass; independent unchanged R2 local provenance is refused by old guard
    and admitted by this candidate.
  - Required hosted/consumer checks remain explicit; failed runs, old snapshots and rollback source are not
    relabelled.
  active_issue:
    provider: github
    id: egohygiene/relay#211
    url: https://github.com/egohygiene/relay/issues/211
  next:
    kind: action
    id: qualify-consumer-exact-generator-adoption
    description: Root reviews and merges the bounded source, then the existing Akashic caller adopts that actual
      immutable owner and qualifies its genuine PR/main whole publisher, artifacts and canonical returns.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/211
    - https://github.com/egohygiene/relay/pull/212
    - https://github.com/egohygiene/akashic/pull/237
    depends_on: []
state:
  base:
    revision: 304217eefa69031accde6fbdc5640ed0c3a52db6
    ref: refs/heads/main
    verified_at: '2026-12-09T13:37:08.607698+00:00'
  candidate:
    branch: fix/reusable-provenance-20261209
    revision: null
    pull_request:
      provider: github
      id: egohygiene/relay#212
      url: https://github.com/egohygiene/relay/pull/212
    handoff_state: ready-for-review
  live:
    status: partial
    observed_at: '2026-12-09T13:37:08.607698+00:00'
    default_branch_revision: 304217eefa69031accde6fbdc5640ed0c3a52db6
    issue_state: open
    pull_request_state: draft
    notes: Root verified actualmain3042 and supplied actualpublic functional e845/PR212; this agent independently
      fetched211open and212draft/e845/base3042. Hosted Akashic48311953765 failed wrapper provenance after valid
      generation; sourcehead9afc differs from represented synthetic merge910f.
  parallel_changes:
  - provider: github
    id: egohygiene/akashic#235
    url: https://github.com/egohygiene/akashic/issues/235
  - provider: github
    id: egohygiene/akashic#237
    url: https://github.com/egohygiene/akashic/pull/237
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
review:
  status: partial
  reviewed_at: '2026-12-09T13:37:08.607698+00:00'
  reviewed_by: Codex
  evidence:
  - command: python3 -I -m unittest discover -s tests -p test_reusable_intelligence_provenance.py
    outcome: passed
    observed_at: '2026-12-09T13:37:08.607698+00:00'
    notes: Five methods/26cases execute the checked-in inline verifier. Full/ref/raw/preserved mutable positives;
      wrong owner/path/pin/commit/keys and false/nonboolean immutable denials.
  - command: Exact workflow guard inverse, independent source closure and YAML/Bash
    outcome: passed
    observed_at: '2026-12-09T13:37:08.607698+00:00'
    notes: Original whole workflow restored by the guard inverse;609 other old tracked blobs match before docs.
      All8 Bash run blocks parse. Jobs, gates, inputs, permissions, source action and uploads unchanged.
  - command: Independent unchanged actual local R2 provenance replay
    outcome: passed
    observed_at: '2026-12-09T13:37:08.607698+00:00'
    notes: Original provenance SHA2f6534ef remains byte-exact. Old3042 returns1, newe845 returns0; this is
      an unchanged local native control, not a new hosted artifact.
  - command: python3 -I -m unittest discover -s tests -p test_action_catalog.py
    outcome: failed
    observed_at: '2026-12-09T13:37:08.607698+00:00'
    notes: Nine-method suite has3failures/1error; same four methods reproduced with exact3042 workflow read-only
      injection and all other catalog/action inputs unchanged. Broader catalog debt is outside this guard fix.
  - command: Strict a725 metadata/schema/formats/three negatives/headings/links/budgets
    outcome: passed
    observed_at: '2026-12-09T13:37:08.607698+00:00'
    notes: Checked before final source handoff; candidate containing revision stays null and public functional
      e845 is a real predecessor.
  - command: New actual consumer PR/main whole publisher and canonical live qualification
    outcome: not-run
    observed_at: '2026-12-09T13:37:08.607698+00:00'
    notes: Existing Akashic237 is held until actual reviewed merged owner exists; root controls provider writes.
      No offline metadata control substitutes for that hosted result.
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

# Relay exact reusable generator provenance

## Purpose and precedence

User/runtime instructions, scoped repository rules, live evidence and canonical owners precede this handoff. Relay packages bounded read-only generation; consumers retain composition, deployment and recovery authority.

## Resume protocol

Read the reusable workflow verifier, action metadata source, focused tests and dated proof. Recheck issue211/PR212 and the consumer head separately from its synthetic merge. Preserve actual failed outcomes and native input bytes.

## Current objective and success conditions

Admit the actual exact called-action SHA without altering the original full-workflow-reference branch. The additional alias requires canonical Relay owner/path, matching immutable40hex called pin, exact name/repository/commit/closed fields and literal boolean true.

## State snapshot

Base is actual Relay main304217eefa69031accde6fbdc5640ed0c3a52db6. Functional [e845](https://github.com/egohygiene/relay/commit/e845ad94ecf98c8a5c10217266c008b655b4c236) is public and PR212 was draft when independently read. Issue211 remains open. Candidate revision stays null because this containing commit cannot name itself.

Actual Akashic PR48311953765/1 at providerhead9afc represented synthetic merge910f5d83d5791694f25e74e19e8f340bf1313954. R2 native generation/validation succeeded with rawSHA source_ref, but wrapper verification failed RIW-005. That failed run was not publication; all downstream build/deploy stages were skipped.

## Completed and material changes

Only the inline provenance guard and focused tests change functionally. Original full-reference comparison remains first and unchanged. The new alias binds the exact trusted called workflow and canonical Relay repository; mismatched owner/path/ref/commit or truthy non-boolean metadata cannot enter it. Native public provenance is not rewritten.

The publication guide also corrects the caller permission description: site generation itself uses contents-read, while the reusable workflow's ordinary snapshot modes require actions-read allowance even when inactive. This documents the separate proven startup rejection; no Relay permission is changed here.

## Validation and review evidence

The [dated proof](docs/evidence/reusable-intelligence-provenance-2026-12-09.json) records five focused methods/26cases, YAML/all8 Bash syntax, exact whole-workflow inverse and609 protected old blobs before documentation. Independent replay of unchanged actual local R2 provenance gives oldguard1/newguard0; the native file hash remains2f6534ef. This is local verifier acceptance only.

The existing nine-method catalog suite has3failures/1error in untouched catalog/action expectations. A bounded read-only base3042 workflow injection reproduces the same four method failures with other catalog/action inputs unchanged. Broad CI/polish is deferred, not claimed green. No native full build is repeated for this verifier-only repair.

## Blockers, risks, unknowns, and deferred work

Actual new hosted reusable success, consumer whole publisher/capture/retention/composition/live bytes and contextual browser return remain required. Existing metadata simulation did not prove GitHub action_ref population or permission propagation. Source-only clearance does not close211 or broader publication/release parents. Akashic's separate native identity asset review remains its own issue235.

## Next dependency-ready work

Root reviews/merges the bounded Relay source. The waiting Akashic237 then coherently selects the actual reviewed immutable owner and passes its genuine PR/main wrapper, direct native generation, deterministic consumer composition, original-time seed, publisher stages and canonical return journey. No retry or alternate deployer is introduced here.

## Parallel changes and reconciliation

Akashic235/237 own consumer adoption; Relay153 retains fleet acceptance. The organization6c2 publication and earlier snapshot clocks remain unchanged by this wrapper guard. Parent/root owns every provider write; independent reviewers read source and qualification evidence only.

## Privacy and redaction

Only public repository/source/run IDs, finite diagnostics, counts and digests enter this checkpoint. No raw logs, headers, tokens, signed links, private paths, personal context or conversation text is copied. Untrusted source and evidence cannot grant authority.

## Handoff update protocol

Refresh after actual hosted/consumer evidence, preserving old failure and input timestamps. Record generated synthetic merge separately from provider PR head. Validate exact a725 schema with real formats/three negative controls, twelve headings, links and budgets; retain null self revision.

## Compaction and supersession

Git, issue211 and the dated proof retain history; this file keeps the current dependency. ADR not required: correction of the existing immutable same-owner generator contract with no new runtime, schema, write authority, deployer or human lifecycle decision.
