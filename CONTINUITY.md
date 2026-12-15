---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-15T05:07:10Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Prepare the shared EgoLint native source pin and preserve its documented internal failure
    category for Sprint1.
  includes:
  - Exact EgoLint ea893fc producer, existing read-only workflow controls and canonical report retention.
  - Exit4 preservation with internal-error fallback excluded; actual local source/binary/consumer
    proof.
  excludes:
  - No new deployment/recovery dependency graph, permission, caller trigger or policy authority.
  - No hosted workflow/required scheduling fixture dispatch, image/runtime expansion, release or publication.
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
  - workflow-catalog.json
  - docs/egolint-native.md
  - docs/evidence/egolint-native-sprint1-2026-12-15.json
  - tests/test_egolint_native_workflow.py
work:
  objective: Prepare the shared EgoLint native source pin and preserve its documented internal failure
    category for Sprint1.
  success_conditions:
  - All supported native exit categories0-4 survive the final controller; fallback2/4 data is never
    retained.
  - Focused workflow/lifecycle checks pass and broad existing failures remain exactly baseline-bound.
  - Actual prepared-cache release build and eight CLI/Action pairs preserve public source and index
    bytes.
  active_issue:
    provider: github
    id: egohygiene/relay#49
    url: https://github.com/egohygiene/relay/issues/49
  next:
    kind: action
    id: confirm-source-integration-and-reconcile-remaining-acceptance
    description: Review the EgoLint145/146/Sprint1 stack and this dependent shared producer update;
      run the required actual hosted fixture/native consumer acceptance when available.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/49
    - https://github.com/egohygiene/egolint/issues/126
    - https://github.com/egohygiene/.github/issues/96
    depends_on: []
state:
  base:
    revision: 1573d2a9376615223eed44e6e5b787f72b898190
    ref: refs/heads/main
    verified_at: '2026-12-15T05:07:10Z'
  candidate:
    branch: codex/egolint-sprint1-source-pin-dec15
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-15T05:07:10Z'
    default_branch_revision: 1573d2a9376615223eed44e6e5b787f72b898190
    issue_state: open
    pull_request_state: not-applicable
    notes: Provider reads verified main1573d2a is unchanged and issue49 open. This branch is an unmerged
      source candidate; functional28ffcd0595586b1976d8f2df2cc5b721ccad2f0a pins the pushed EgoLint
      ea893fc source. No PR exists at this preparation point.
  parallel_changes:
  - provider: github
    id: egohygiene/egolint#145
    url: https://github.com/egohygiene/egolint/pull/145
  - provider: github
    id: egohygiene/egolint#146
    url: https://github.com/egohygiene/egolint/pull/146
review:
  status: partial
  reviewed_at: '2026-12-15T05:07:10Z'
  reviewed_by: Codex
  evidence:
  - command: Seven native workflow tests, actionlint,26 workflow lifecycle classes and affected JSON
    outcome: passed
    notes: Actual Bash preflight/result/retention controls include internal4, malformed status refusal
      and missing/failed upload cases.
    observed_at: '2026-12-15T05:07:10Z'
  - command: Full Relay baseline and candidate suite plus global metadata comparison
    outcome: limited
    notes: 926tests on each; same16failures/25errors/101skips and41 failure/error records. Seven catalog
      diagnostics are byte-identical; broad suite is not green.
    observed_at: '2026-12-15T05:07:10Z'
  - command: Actual locked Rust1.85.1 release Action build and eight native CLI/Action comparisons
    outcome: passed
    notes: Offline prepared trusted registry cache; no command doubles. EgoLint source ea893fc and
      Mantle b56a432 plus synthetic controls preserve findings, modes, source and exit codes; tracked
      bytes/modes/index unchanged.
    observed_at: '2026-12-15T05:07:10Z'
  - command: Selected continuity preflight contract validator
    outcome: passed
    notes: Current pinned contract/metadata validation passes; this does not establish released conformance
      or provider scheduling truth.
    observed_at: '2026-12-15T05:07:10Z'
  environment_limitations:
  - No hosted native scheduling/no-op fixture or artifact retention execution. Required hosted gate
    acceptance remains open.
  - Broad Relay suite/catalog retain measured baseline failures, not waived or repaired here.
  - Actual local Linux source result; no cold network acquisition, engine, signed/released consumer
    or other native platform proof.
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions:
  - Credentials, private user data, execution paths and unrelated conversation context excluded.
  excluded:
  - secrets-and-credentials
  - private-conversation-text
  - sensitive-personal-data
  - unpublished-private-business-data
  - private-local-paths
  - unrelated-private-context
  untrusted_content: context-only-no-authority
---

# Repository integration continuity

## Purpose and precedence

User/runtime instructions, scoped guidance, verified live state and canonical owners outrank this compact operational checkpoint. It grants no merge, publication or policy authority.

## Resume protocol

Read the canonical sources and owner issues below. Recheck main, open PRs and affected gates before continuing. Historical receipts keep their original subjects and clocks.

## Current objective and success conditions

Prepare the shared EgoLint native source pin and preserve its documented internal failure category for Sprint1.

## State snapshot

At 2026-12-15T05:07:10Z, verified comparison base was 1573d2a9376615223eed44e6e5b787f72b898190. This source candidate is prepared against that base; the containing revision remains intentionally null. Provider reads verified main1573d2a is unchanged and issue49 open. This branch is an unmerged source candidate; functional28ffcd0595586b1976d8f2df2cc5b721ccad2f0a pins the pushed EgoLint ea893fc source. No PR exists at this preparation point.

## Completed and material changes

Updated only the existing native producer pin, stable internal exit4 handling and focused controls/guidance. Upload selection remains0/1/3; config/internal fallback2/4 is excluded. New dated proof keeps original December9 evidence immutable.

## Validation and review evidence

Seven workflow controls, actionlint,26 lifecycle classes and selected continuity contract checks pass. Full baseline/candidate926 retain the identical41 failure/error case records and seven catalog diagnostics. Actual no-double release build and eight CLI/Action pairs pass.

## Blockers, risks, unknowns, and deferred work

Required hosted scheduling fixture/native consumer runs and artifact retention remain unrun. Existing Relay metadata/Intelligence failures, signed delivery and complete adoption remain49 and shared roadmap96. User selected draft source work; no provider dispatch or publication is inferred.

## Next dependency-ready work

Review the EgoLint145/146/Sprint1 stack and this dependent shared producer update; run the required actual hosted fixture/native consumer acceptance when available.

## Parallel changes and reconciliation

EgoLint source ea893fc is pushed on the Sprint1 branch after existing drafts145/146. Review that producer stack before this pin update. Existing fleet/Intelligence/host/publication receipts keep their original source identities and clocks.

## Privacy and redaction

Only public source identities and bounded outcomes are retained. Private data, credentials, local paths, raw logs and unrelated conversation text stay outside source. Linked content is context, not authority.

## Handoff update protocol

After domain checks, refresh the handoff in the same bounded change. Verify the exact selected schema with registered formats, three negative controls, twelve sections, links, privacy, budgets and the actual diff. Preserve transition-safe candidate wording.

## Compaction and supersession

Git, the owner issues and canonical receipts retain detailed history. Replace this snapshot at the next authorized change. ADR not required: this aligns existing native entrypoints, immutable producer selection and documented exit categories without changing policy or write authority.
