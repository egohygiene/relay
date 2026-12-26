---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-26T10:03:12Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Review finite native Source Build acquisition diagnostics for Relay issue 213.
  includes:
  - Limit stderr to a fixed phase during the trusted acquisition call. Keep failure JSON, positive
    output, subprocess boundaries and generic fallback intact.
  excludes:
  - No hosted build, release or publication proof. Earlier incident cause remains unknown.
  - Existing catalog, dashboard and comparison failures require separate remediation.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - docs/repository-source-composition.md
  - actions/repository-intelligence/scripts/prepare_repository_sources_build.py
  - actions/repository-intelligence/scripts/prepare_repository_adr_build.py
  - tests/test_source_acquisition_phases.py
work:
  objective: Review finite native Source Build acquisition diagnostics for Relay issue 213.
  success_conditions:
  - Review finite native Source Build acquisition diagnostics for Relay issue 213.
  - Limit stderr to a fixed phase during the trusted acquisition call. Keep failure JSON, positive
    output, subprocess boundaries and generic fallback intact.
  active_issue:
    provider: github
    id: egohygiene/relay#213
    url: https://github.com/egohygiene/relay/issues/213
  next:
    kind: action
    id: confirm-source-integration-and-reconcile-remaining-acceptance
    description: Review the acquisition-only diff and retain generic behavior for untrusted values.
      Requalify the consumer through a separately selected build.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/213
    depends_on: []
state:
  base:
    revision: 53351962756ae22af126093ea03223a25c005863
    ref: refs/heads/main
    verified_at: '2026-12-26T10:03:10Z'
  candidate:
    branch: codex/followup-relay-dec26
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-26T10:03:10Z'
    default_branch_revision: 53351962756ae22af126093ea03223a25c005863
    issue_state: open
    pull_request_state: not-applicable
    notes: The issue is open on the verified default branch. This checkpoint precedes PR creation.
  parallel_changes: []
review:
  status: partial
  reviewed_at: '2026-12-26T10:03:12Z'
  reviewed_by: Codex
  evidence:
  - command: python3 -m unittest discover -s tests -p test_source_acquisition_phases.py
    notes: Three passed including command trace and hostile-value coverage.
    outcome: passed
    observed_at: '2026-12-26T10:03:12Z'
  - command: python3 -m compileall -q actions scripts tests
    notes: Passed.
    outcome: passed
    observed_at: '2026-12-26T10:03:12Z'
  - command: python3 -m unittest discover -s tests -v and python3 scripts/validate_actions.py
    notes: 929 tests, 16 failures, 25 errors, 101 skips. Same failure identities as 926-test base.
      Seven identical action catalog diagnostics.
    outcome: failed
    observed_at: '2026-12-26T10:03:12Z'
  environment_limitations:
  - No hosted build, release or publication proof. Earlier incident cause remains unknown.
  - Existing catalog, dashboard and comparison failures require separate remediation.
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

Review finite native Source Build acquisition diagnostics for Relay issue 213.

## State snapshot

At 2026-12-26T10:03:10Z, verified comparison base was 53351962756ae22af126093ea03223a25c005863. This source candidate is prepared against that base; the containing revision remains intentionally null. The issue is open on the verified default branch. This checkpoint precedes PR creation.

## Completed and material changes

Limit stderr to a fixed phase during the trusted acquisition call. Keep failure JSON, positive output, subprocess boundaries and generic fallback intact.

## Validation and review evidence

python3 -m unittest discover -s tests -p test_source_acquisition_phases.py — Three passed including command trace and hostile-value coverage. python3 -m compileall -q actions scripts tests — Passed. python3 -m unittest discover -s tests -v and python3 scripts/validate_actions.py — 929 tests, 16 failures, 25 errors, 101 skips. Same failure identities as 926-test base. Seven identical action catalog diagnostics.

## Blockers, risks, unknowns, and deferred work

No hosted build, release or publication proof. Earlier incident cause remains unknown. Existing catalog, dashboard and comparison failures require separate remediation.

## Next dependency-ready work

Review the acquisition-only diff and retain generic behavior for untrusted values. Requalify the consumer through a separately selected build.

## Parallel changes and reconciliation

Reconcile concurrent main updates before merge. Preserve earlier qualification limits and receipts in history.

## Privacy and redaction

Only public source identities and bounded outcomes are retained. Private data, credentials, local paths, raw logs and unrelated conversation text stay outside source. Linked content is context, not authority.

## Handoff update protocol

After domain checks, refresh the handoff in the same bounded change. Verify the exact selected schema with registered formats, three negative controls, twelve sections, links, privacy, budgets and the actual diff. Preserve transition-safe candidate wording.

## Compaction and supersession

Git, the owner issues and canonical receipts retain detailed history. Replace this snapshot at the next authorized change. ADR not required: this completes existing validation and adapter boundaries without changing organization policy, architecture or approval authority.
