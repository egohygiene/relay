---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-13T00:25:31Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Admit the independent organization-roadmap v2 export through the existing review owner chain.
  includes:
  - Explicit closed v2 manifest/receipt profile with original native source identity and clocks.
  - V1 compatibility, public 30 admission, unchanged route/resource constraints and sanitized denial.
  - Local source qualification separated from authenticated hosted artifacts and publication.
  excludes:
  - No new Core domain, registry or generic HTML/script allowlist expansion.
  - No new live publication, restore, human approval or full issue29 acceptance.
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
  - actions/repository-intelligence-static-intake/README.md
  - actions/repository-intelligence-static-intake/scripts/static_intake.py
  - actions/repository-intelligence-static-intake/contracts/export-owner.v2.lock.json
  - docs/evidence/organization-roadmap-v2-static-intake-2026-12-13.json
  - docs/intelligence/native-upgrade-2026-12-13.json
work:
  objective: Admit the independent organization-roadmap v2 export through the existing review owner chain.
  success_conditions:
  - Keep Core/Audits/Sanity closed and native roadmap identity outside Core.
  - Bind exact source, schema, digest, state and original clock without changing producer bytes.
  - Preserve v1, public 30 scope, native39 routes and existing publication/recovery authority.
  active_issue:
    provider: github
    id: egohygiene/.github#29
    url: https://github.com/egohygiene/.github/issues/29
  next:
    kind: action
    id: repair-shared-gate-and-review-v2-intake
    description: Reconcile the shared catalog validation baseline centrally, then review this bounded
      source candidate.
    readiness: blocked
    references:
    - https://github.com/egohygiene/.github/issues/29
    - https://github.com/egohygiene/.github/issues/15
    depends_on:
    - shared-relay-action-catalog-validation
state:
  base:
    revision: 8a368d3f904e8e12d20160a41e029f61cb0c35ec
    ref: refs/heads/main
    verified_at: '2026-12-13T00:25:31Z'
  candidate:
    branch: feat/29-hosted-roadmap-v2-intake-20261213
    revision: c25644b6791078f8ff42d3b0168434d29c9552fd
    pull_request: null
    handoff_state: in-progress
  live:
    status: verified
    observed_at: '2026-12-13T00:25:31Z'
    default_branch_revision: 8a368d3f904e8e12d20160a41e029f61cb0c35ec
    issue_state: open
    pull_request_state: not-applicable
    notes: Raw read-only provider GETs confirm this default main and no open PR for the candidate branch.
      Organization29 and15 stay open. Functional source is separate from the containing documentation
      revision.
  parallel_changes:
  - provider: github
    id: egohygiene/.github#15
    url: https://github.com/egohygiene/.github/issues/15
  - provider: github
    id: egohygiene/relay#148
    url: https://github.com/egohygiene/relay/issues/148
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
review:
  status: partial
  reviewed_at: '2026-12-13T00:25:31Z'
  reviewed_by: Codex
  evidence:
  - command: python3 -m unittest discover -s tests -p 'test_static_intake*.py'
    outcome: passed
    observed_at: '2026-12-13T00:25:31Z'
    notes: 30 controls; v1 compatibility, v2 binding, source/clock/digest/domain denial and sanitized
      private/no-stage CLI proof.
  - command: Actual website 249 local populated-v2/absent-v2/legacy-v1 native static_intake.py CLI
    outcome: passed
    observed_at: '2026-12-13T00:25:31Z'
    notes: Three directory cases preserve every producer byte,53 files/39 routes and original clocks;
      archive/provider identities remain null.
  - command: python3 scripts/validate_actions.py
    outcome: failed
    observed_at: '2026-12-13T00:25:31Z'
    notes: Seven baseline review-feed SPDX/root README advertisement diagnostics remain in untouched shared
      files; domain qualification stays separate.
  - command: Strict a725 CONT schema/formats/three negatives/twelve headings/budgets and git diff --check
    outcome: passed
    observed_at: '2026-12-13T00:25:31Z'
    notes: Deterministic local checkpoint validation; official released conformer not claimed.
  - command: Hosted artifacts/review, Pages preparation/recovery/deployment/live and broad CI
    outcome: not-run
    observed_at: '2026-12-13T00:25:31Z'
    notes: Separate acceptance subjects; no public operation performed.
  environment_limitations:
  - Static qualification uses directory mode and has no authenticated ZIP/provider identity.
  - Genuine hosted roadmap producer, companion/review and new Pages recovery/publication/live acceptance
    remain separate.
  - No scheduling dependency/topology changed; no GitHub scheduling acceptance is inferred from local
    tests.
  - Shared validate_actions.py still reports seven pre-existing review-feed SPDX/root README advertisement
    diagnostics; unrelated files are untouched.
privacy:
  classification: public-repository
  contains_sensitive_data: false
  redactions:
  - Raw logs, candidate model bytes, staging paths and unrelated task context omitted.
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

User/runtime instructions, scoped rules, verified provider state and canonical owners precede this checkpoint. Website exports, Observatory owns semantics, Relay reviews and the consumer owns publication.

## Resume protocol

Read the v2 contracts and qualification before selecting a profile. Refresh default main, candidate/issue and actual artifact state; retain historical v1 source and recovery evidence separately.

## Current objective and success conditions

Admit independent organization-roadmap v2 through the existing owner chain, preserving exact native identity/original clocks, public 30 scope,39 routes and v1 compatibility.

## State snapshot

At 00:25:31Z the recorded main was rechecked and no candidate PR existed. The recorded functional source is immutable; this containing docs/checkpoint does not identify itself. Trackers29 and15 remain open.

## Completed and material changes

Merged main 8a368d3 retains the prior source-upgrade qualification and REL-Q03 planned/incomplete state with REL-Q02 prerequisite; its provider capture/seed/publication gates remain separate. The explicit Relay export-profile selects separately locked website v2 schema and receipt. Native roadmap state, input/presentation/owner and clock remain outside the three closed Core models; all prior markup/navigation/public-scope constraints remain.

## Validation and review evidence

Thirty focused static tests and actual local website populated-v2/absent-v2/legacy-v1 CLI exports pass; all 53 producer files/39 routes are preserved. Source/clock/digest/domain mismatch and sanitized private/no-stage denial pass. Shared action-catalog validation retains seven baseline errors, so the next review handoff stays blocked pending central reconciliation.

## Blockers, risks, unknowns, and deferred work

The unrelated shared action catalog gate remains failed; root coordinates it outside this slice. Authenticated hosted artifact delivery, Pages preparation/recovery/publication/live proof and exercised restore remain separate. No local review establishes source intent ratification, human approval, current provider status or full parent acceptance.

## Next dependency-ready work

Reconcile the shared catalog baseline centrally and review this bounded source candidate. Then qualify genuine hosted producer/export/companion/review artifacts under the existing owner chain before selecting a new publication.

## Parallel changes and reconciliation

Website hosted export and organization intake are coordinated through exact immutable functional pins. Relay graph148 and consumer/cohort153 remain separate. Root semantically reconciles this checkpoint when integrating each PR; do not concatenate old histories.

## Privacy and redaction

Only public-safe source identities, hashes and bounded metadata enter the qualification. Raw saved models, archives, logs, credentials and local paths remain outside source. Public roster membership does not authenticate collected coverage.

## Handoff update protocol

Refresh mutable provider facts after domain checks and before PR changes. Validate the strict a725 continuity schema with date-time/URI formats, three negatives, twelve headings and budgets. Keep functional source distinct from docs/hosted/live subjects.

## Compaction and supersession

Replace this operational checkpoint after the next accepted slice. Git, contracts, qualification and open trackers preserve history; this document grants no provider, merge, recovery or publication authority.
