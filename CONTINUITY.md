---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-15T05:23:11Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Prepare the shared EgoLint native source pin and preserve its documented internal failure
    category for Sprint1.
  includes:
  - Exact final EgoLint5c0f8e8 producer, existing read-only workflow controls and canonical retention.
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
  - docs/evidence/egolint-native-sprint1-final-2026-12-15.json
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
    verified_at: '2026-12-15T05:23:11Z'
  candidate:
    branch: codex/egolint-sprint1-source-pin-dec15
    revision: null
    pull_request:
      provider: github
      id: egohygiene/relay#224
      url: https://github.com/egohygiene/relay/pull/224
    handoff_state: review-reference-recorded
  live:
    status: verified
    observed_at: '2026-12-15T05:23:11Z'
    default_branch_revision: 1573d2a9376615223eed44e6e5b787f72b898190
    issue_state: open
    pull_request_state: open
    notes: Provider reads verified main1573d2a unchanged; issue49 and draft224 are open. This local
      successor selects final EgoLint5c0f8e8914c8ce1ee0cf37e66fdf9d2f85ee4d77. Prior public source5b8618a
      and initial ea893fc proof remain historical; the current functional successor is5a96308eb28347bd3990049669b91f54aaa24242.
  parallel_changes:
  - provider: github
    id: egohygiene/egolint#145
    url: https://github.com/egohygiene/egolint/pull/145
  - provider: github
    id: egohygiene/egolint#146
    url: https://github.com/egohygiene/egolint/pull/146
review:
  status: partial
  reviewed_at: '2026-12-15T05:23:11Z'
  reviewed_by: Codex
  evidence:
  - command: Seven native workflow tests, actionlint,26 workflow lifecycle classes and affected JSON
    outcome: passed
    notes: Actual Bash preflight/result/retention controls include internal4, malformed status refusal
      and missing/failed upload cases.
    observed_at: '2026-12-15T05:23:11Z'
  - command: Full Relay baseline and candidate suite plus global metadata comparison
    outcome: limited
    notes: 926tests on each; same16failures/25errors/101skips and41 failure/error records. Seven catalog
      diagnostics are byte-identical; broad suite is not green.
    observed_at: '2026-12-15T05:23:11Z'
  - command: Actual locked Rust1.85.1 release Action build and eight native CLI/Action comparisons
    outcome: passed
    notes: Final EgoLint5c0f8e8 repeated all eight no-double pairs with Rust1.85.1 and prepared trusted
      offline cache. Exact EgoLint/Mantle plus synthetic identities preserve findings, modes, source,
      exits and tracked bytes/modes/index. Initial ea893fc proof remains distinct.
    observed_at: '2026-12-15T05:23:11Z'
  - command: Selected continuity preflight contract validator
    outcome: passed
    notes: Current pinned contract/metadata validation passes; this does not establish released conformance
      or provider scheduling truth.
    observed_at: '2026-12-15T05:23:11Z'
  - command: Actual native continuity using the selected repository policy
    outcome: passed
    notes: Focused continuity status valid with only the proposed/unreleased-contract warning; overall
      native exit1 retains unrelated existing portability findings.
    observed_at: '2026-12-15T05:23:11Z'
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

At 2026-12-15T05:23:11Z, verified comparison base was 1573d2a9376615223eed44e6e5b787f72b898190. This source candidate is prepared against that base; the containing revision remains intentionally null. Provider reads verified main1573d2a unchanged; issue49 and draft224 are open. This local successor selects final EgoLint5c0f8e8914c8ce1ee0cf37e66fdf9d2f85ee4d77. Prior public source5b8618a and initial ea893fc proof remain historical; the current functional successor is5a96308eb28347bd3990049669b91f54aaa24242.

## Completed and material changes

Updated only the existing native producer pin, stable internal exit4 handling and focused controls/guidance. Upload selection remains0/1/3; config/internal fallback2/4 is excluded. New dated proof keeps original December9 evidence immutable.

## Validation and review evidence

Final seven workflow controls, actionlint,26 lifecycle classes and selected continuity contract checks pass. Broad baseline/controller candidate926 retain identical41 failure/error cases and seven catalog diagnostics; final change after that replay is a producer pin/documented proof update. Final5c source repeats all eight no-double CLI/Action pairs. Native continuity status valid.

## Blockers, risks, unknowns, and deferred work

Required hosted scheduling fixture/native consumer runs and artifact retention remain unrun. Existing Relay metadata/Intelligence failures, signed delivery and complete adoption remain49 and shared roadmap96. User selected draft source work; no provider dispatch or publication is inferred.

## Next dependency-ready work

Review the EgoLint145/146/Sprint1 stack and this dependent shared producer update; run the required actual hosted fixture/native consumer acceptance when available.

## Parallel changes and reconciliation

EgoLint source5c0f8e8 is pushed after existing145/146 and the initial Sprint1 source; current producer pins are source-qualified draft inputs. Review that stack before Relay224. Initial ea893fc and all old fleet/Intelligence receipts retain their original subjects and clocks.

## Privacy and redaction

Only public source identities and bounded outcomes are retained. Private data, credentials, local paths, raw logs and unrelated conversation text stay outside source. Linked content is context, not authority.

## Handoff update protocol

After domain checks, refresh the handoff in the same bounded change. Verify the exact selected schema with registered formats, three negative controls, twelve sections, links, privacy, budgets and the actual diff. Preserve transition-safe candidate wording.

## Compaction and supersession

Git, the owner issues and canonical receipts retain detailed history. Replace this snapshot at the next authorized change. ADR not required: this aligns existing native entrypoints, immutable producer selection and documented exit categories without changing policy or write authority.
