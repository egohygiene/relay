---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-09T18:31:39.929141+00:00'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Connect pinned EgoLint native adoption modes to a read-only reusable workflow and prepare manual
    consumer trials.
  includes:
  - Immutable producer/consumer separation, actual caller event, canonical opt-in retention and effective
    exit preservation.
  - Actual local Action/Cargo canaries and explicit unchanged-base broader validation debt.
  excludes:
  - Hosted workflow dispatch, publication, engine execution and activation of existing deployment/recovery
    gates.
  - Redefinition of sibling policy, read models, ontology, release authority or historical rollback evidence.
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
  - .github/workflows/egolint-native.yml
  - action-catalog.json
  - workflow-catalog.json
  - catalog/ci-run-lifecycle.json
  - docs/egolint-native.md
  - docs/evidence/egolint-native-trial-2026-12-09.json
  - tests/test_egolint_native_workflow.py
  - https://github.com/egohygiene/relay/issues/49
work:
  objective: Connect pinned EgoLint native adoption modes to a read-only reusable workflow and prepare
    manual consumer trials.
  success_conditions:
  - Preserve EgoLint-owned mode, config, invocation, findings and error behavior.
  - Keep consumer code separate from the immutable executable producer and retain canonical reports only
    by explicit choice.
  - Record actual native canaries without claiming hosted or full-library acceptance.
  active_issue:
    provider: github
    id: egohygiene/relay#49
    url: https://github.com/egohygiene/relay/issues/49
  next:
    kind: action
    id: review-native-pilot-and-consumer-callers
    description: Review the bounded native source and manual caller pins; resolve broader baseline validation
      debt and separately qualify hosted/released acceptance.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/49
    - https://github.com/egohygiene/egolint/pull/142
    - https://github.com/egohygiene/relay/issues/101
    depends_on: []
state:
  base:
    revision: a9417ae087f6ff179342c86d34022ed074d4e3de
    ref: refs/heads/main
    verified_at: '2026-12-09T18:31:39.929141+00:00'
  candidate:
    branch: codex/egolint-connect-dec9
    revision: null
    pull_request: null
    handoff_state: in-progress
  live:
    status: verified
    observed_at: '2026-12-09T18:31:39.929141+00:00'
    default_branch_revision: a9417ae087f6ff179342c86d34022ed074d4e3de
    issue_state: open
    pull_request_state: not-applicable
    notes: Rechecked maina941 and no open Relay PR. Issue49 remains open; exact EgoLint producerf26e5a1
      is public draft142. Earlier approved EgoLint139/140/141 are merged. No new Relay draft existed at
      observation.
  parallel_changes:
  - provider: github
    id: egohygiene/egolint#142
    url: https://github.com/egohygiene/egolint/pull/142
review:
  status: partial
  reviewed_at: '2026-12-09T18:31:39.929141+00:00'
  reviewed_by: Codex
  evidence:
  - command: Focused native workflow and lifecycle unittest discovery; actionlint1.7.7; bash -n; configured
      Ruff
    outcome: passed
    notes: 7 native workflow tests and5 lifecycle tests pass. Actual Bash preflight/gates, all4 Bash syntax
      blocks and immutable-input metadata are checked; actionlint disables shellcheck/pyflakes integrations.
    observed_at: '2026-12-09T18:31:39.929141+00:00'
  - command: Actual pinned EgoLint Action entrypoint with real Cargo and compiled CLI on EgoLint/Mantle
      source
    outcome: passed
    notes: Three local runs use prepared registry/target caches with no command double. EgoLint observe0/0findings;
      Mantle observe0 and enforce1 retain identical222 findings. Source/index and canonical JSON/SARIF
      are preserved.
    observed_at: '2026-12-09T18:31:39.929141+00:00'
  - command: Full candidate and exact unchanged-main unittest discovery
    outcome: failed
    notes: Candidate883 tests versus base876 retain the same16failures/25errors/93skips and41 exact problem
      case records. Broader Intelligence/catalog test acceptance remains unresolved.
    observed_at: '2026-12-09T18:31:39.929141+00:00'
  - command: validate_actions.py catalog diagnostic comparison and scoped workflow catalog; CI lifecycle
      inventory
    outcome: limited
    notes: Global catalog retains the same8 baseline diagnostics exactly. Native workflow inventories,
      authority and lifecycle pass; no new global diagnostic is introduced.
    observed_at: '2026-12-09T18:31:39.929141+00:00'
  - command: Pinned a725 continuity schema, real formats/negative controls, headings/privacy/budgets;
      continuity preflight contract validation
    outcome: passed
    notes: Strict metadata and three invalid controls checked before draft creation. No separately selected
      native consumer-policy conformance or full-library success is inferred.
    observed_at: '2026-12-09T18:31:39.929141+00:00'
  environment_limitations:
  - No hosted workflow_call, artifact upload, act, engine build/run, signing or publication was performed.
  - Local canaries are Linuxx86_64 and reuse prepared Cargo caches; they do not qualify fresh network
    acquisition.
  - Full Relay validation remains red with independently reproduced unchanged-base failures/errors/skips.
  - Health150 and declared-dependency148 admission retain their existing owner contracts; this workflow
    does not create a snapshot or ontology.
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

# Relay native EgoLint pilot

## Purpose and precedence

User/runtime instructions, scoped rules, live state and canonical owner sources precede this checkpoint. EgoLint owns lint semantics; Relay owns bounded execution; consumers own invocation and adoption.

## Resume protocol

Read the new workflow, three catalogs, guide and actual qualification receipt. Recheck main and producer draft142 before selecting the source. The earlier provenance repair remains merged at the base; its consumer/publication gates retain their own evidence.

## Current objective and success conditions

Connect pinned EgoLint native adoption modes to a read-only reusable workflow and prepare manual consumer trials.

## State snapshot

Main was `a9417ae087f6ff179342c86d34022ed074d4e3de` at `2026-12-09T18:31:39.929141+00:00`. This candidate has no PR yet and leaves its containing revision null. EgoLint142 supplies exact producerf26e5a1; prior139/140/141 are verified merged.

## Completed and material changes

Add the experimental native-only reusable workflow and catalog/lifecycle declarations. Preserve authenticated caller events, config/mode/date inputs and CLI exit codes. Keep two checkout roots, read-only permissions, bounded runtime and explicit canonical retention. Existing publication/workflow scheduling and rollback bytes are unchanged.

## Validation and review evidence

Seven focused workflow and five lifecycle tests, actionlint and Bash/Ruff checks pass. Actual Action/Cargo canaries inspect two materially different source trees with source/index preservation. The dated receipt retains producer/binary/consumer identities and identical Mantle findings across modes. Full candidate883/base876 retain16failures/25errors/93skips; global catalog retains the exact same8 diagnostics.

## Blockers, risks, unknowns, and deferred work

Full-library validation and hosted/released acceptance remain open; this is an in-progress source pilot. Native Action tests separately double Cargo provisioning, while recorded canaries use actual Cargo. No live publication, engine or non-Linux result is inferred. Health150 needs a revision-bound native-report adapter; architecture data follows existing148 contracts.

## Next dependency-ready work

Review the bounded native source and manual caller pins; resolve broader baseline validation debt and separately qualify hosted/released acceptance.

## Parallel changes and reconciliation

EgoLint142 is the immutable producer dependency. Manual EgoLint/Mantle callers follow the actual reviewed Relay source. Reconcile their checkpoint edits by source evidence; do not rewrite older qualification receipts or reassign sibling ownership.

## Privacy and redaction

Only bounded public identities, counts and hashes enter the receipt/checkpoint. No raw logs, tokens, private paths, protected topology or conversation text are copied. Consumer report upload remains explicit.

## Handoff update protocol

After domain checks, recheck provider state and compare the exact base. Validate the pinned schema with registered formats and negative controls, twelve sections, links, privacy and budgets. Do not relabel current full-suite failures as passing.

## Compaction and supersession

Git, issue49 and the dated receipt preserve history. Replace this operational snapshot on the next authorized change. ADR not required: the adapter implements existing immutable-pin, least-privilege, catalog and sibling-authority decisions without introducing policy or publication authority.
