---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-10T05:17:00Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Qualify the existing canonical roadmap collector and native build interfaces with real immutable
    sources.
  includes:
  - Real alpha.2 source projection, independent source-intent freshness and per-domain coverage.
  - Native local action stages, public interface denial parity and cross-checkout deterministic bundles.
  excludes:
  - Hosted scheduling, artifact delivery, publication and full parent acceptance.
  - New collector pipelines, semantic policy, human source approval or contract repins.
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
  - docs/repository-roadmap-collector.md
  - docs/repository-source-composition.md
  - docs/evidence/roadmap-source-native-2026-12-10.json
  - docs/evidence/roadmap-build-native-2026-12-10.json
  - tests/test_repository_roadmap_source.py
  - tests/test_repository_roadmap_workflow.py
work:
  objective: Qualify the existing canonical roadmap collector and native build interfaces with real immutable
    sources.
  success_conditions:
  - Collect actual canonical source with exact locked validators and stable IDs.
  - Keep stale source intent separate from current collection and unselected domains uncollected.
  - Prove the unchanged local/composite/reusable interface and complete portable native bundles.
  active_issue:
    provider: github
    id: egohygiene/relay#112
    url: https://github.com/egohygiene/relay/issues/112
  next:
    kind: issue
    id: egohygiene/relay#151
    description: Review the qualified foundation and integrate the separately selected source-bound native Health
      adapter through the existing composer.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/151
    - https://github.com/egohygiene/relay/issues/150
    depends_on: []
state:
  base:
    revision: 05bf31cc932213143fbaa8ba000c78832e8c479d
    ref: refs/heads/main
    verified_at: '2026-12-10T05:17:00Z'
  candidate:
    branch: feat/112-113-roadmap-acceptance-20261210
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-10T05:17:00Z'
    default_branch_revision: 05bf31cc932213143fbaa8ba000c78832e8c479d
    issue_state: open
    pull_request_state: not-applicable
    notes: Provider main and open issues112/113 were rechecked; no open Relay PR was observed before this draft.
      Both checkpoints retain later hosted/consumer acceptance. Earlier native lint chain is merged.
  parallel_changes:
  - provider: github
    id: egohygiene/relay#150
    url: https://github.com/egohygiene/relay/issues/150
  - provider: github
    id: egohygiene/relay#151
    url: https://github.com/egohygiene/relay/issues/151
review:
  status: partial
  reviewed_at: '2026-12-10T05:17:00Z'
  reviewed_by: Codex
  evidence:
  - command: Pinned runtime native roadmap source and workflow unittest modules
    outcome: passed
    observed_at: '2026-12-10T05:17:00Z'
    notes: Eight focused methods pass without skips; actual immutable .github source, mixed/private/runtime
      denial, stale intent and failure cleanup are covered.
  - command: Actual eight checked-in action Bash stages in two different checkout paths plus no-snapshot build
    outcome: passed
    observed_at: '2026-12-10T05:17:00Z'
    notes: All33 output files and native source receipt bytes match; original source/index preserved. Missing-input
      build retains unavailable roadmap without a native receipt.
  - command: Strict a725 continuity schema with real formats, three negative controls, twelve sections and budgets
    outcome: passed
    observed_at: '2026-12-10T05:17:00Z'
    notes: Validated immediately before draft creation.
  - command: Hosted reusable scheduling, provider artifact delivery, deployment and full Relay suite
    outcome: not-run
    observed_at: '2026-12-10T05:17:00Z'
    notes: These distinct gates are outside this bounded unchanged-executable acceptance slice; historical broader
      failures are not relabelled passing.
  environment_limitations:
  - Actual local Linux action Bash is not hosted Actions scheduling.
  - Source intent remains stale; provider domains remain uncollected.
  - No source roadmap approval, publication, release or full product acceptance is inferred.
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions:
  - Raw process logs, private paths and unrelated task context are omitted.
  excluded:
  - secrets-and-credentials
  - private-conversation-text
  - sensitive-personal-data
  - unpublished-private-business-data
  - private-local-paths
  - unrelated-private-context
  untrusted_content: context-only-no-authority
---

# Repository continuity

## Purpose and precedence

User/runtime instructions, scoped rules, live state and canonical owners precede this dated checkpoint. Relay qualifies orchestration; sibling owners retain semantics.

## Resume protocol

Read the current collector/composition guides, two dated receipts and focused tests. Refresh provider main and PR state before integration.

## Current objective and success conditions

Qualify the existing canonical roadmap collector and native build interfaces with real immutable sources.

## State snapshot

Main05bf and open112/113 were verified at05:17Z. This candidate is review-ready with no PR at checkpoint time; its containing revision is null. It changes tests, fixtures and qualification documentation only.

## Completed and material changes

A hash-bound actual .github ROADMAP fixture and native alpha.2 regression controls qualify existing source collection. The second checkpoint proves public-interface denial parity and two complete33-file native bundles. No executable action/workflow/collector, owner pin, catalog or publication gate changes.

## Validation and review evidence

Eight focused methods pass without skips. Actual eight-stage action builds match all bytes across checkouts; no-snapshot compatibility remains explicitly unavailable. Dated receipts preserve exact source, runtime, clocks and bundle hashes. Strict continuity validation passes.

## Blockers, risks, unknowns, and deferred work

Hosted scheduling/artifacts, consumer publication and broad acceptance remain separate. Akashic source readiness requires its own source proposal. Existing historical global-suite/catalog debt was not rerun or erased.

## Next dependency-ready work

Review this foundation, then connect issue150 native Health through issue151 existing canonical graph composer. Preserve all nine independent coverage claims and normalize once.

## Parallel changes and reconciliation

The native Health and composition slices are being prepared independently. Reconcile their root handoffs semantically when stacking; do not copy their changes or claim their acceptance here.

## Privacy and redaction

Only public source identities, admitted structured fixture content and hashes enter source. Raw captures, signed URLs, credentials and private staging paths are excluded.

## Handoff update protocol

After project checks, recheck target/main and candidate diff. Refresh this operational snapshot before PR changes and validate pinned schema, real formats, headings and budgets.

## Compaction and supersession

Git and issues112/113 preserve history. Replace this checkpoint for the next authorized candidate; do not close later hosted or parent acceptance from these local proofs.
