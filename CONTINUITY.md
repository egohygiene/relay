---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-10T05:47:08Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Admit source-bound canonical native EgoLint reports into the existing independent Health facets.
  includes:
  - Exact native producer/report contract, independent caller source/policy/executable selection and public
    admission.
  - Bounded retained receipt, existing execution/findings facets and actual Linux canaries.
  excludes:
  - No legacy normalized-report replacement, source-builder implementation or universal Health score.
  - No hosted artifact attestation, consumer publication, new registry, human approval or parent closure.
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
  - actions/repository-intelligence/contracts/native-health-report.v1.lock.json
  - actions/repository-intelligence/scripts/collect_native_health_report.py
  - actions/repository-intelligence/schemas/native-health-admission.v1.schema.json
  - docs/native-health-report-adapter.md
  - docs/evidence/native-health-adapter-2026-12-10.json
  - tests/test_native_health_report.py
work:
  objective: Admit source-bound canonical native EgoLint reports into the existing independent Health facets.
  success_conditions:
  - Reject dirty, mixed, unbound or independently mismatched native reports without disclosing raw content.
  - Preserve native execution, findings, adoption and original clocks separately under partial inventory coverage.
  - Revalidate closed retained results without executing producers or importing third-party dependencies.
  active_issue:
    provider: github
    id: egohygiene/relay#150
    url: https://github.com/egohygiene/relay/issues/150
  next:
    kind: issue
    id: egohygiene/relay#151
    description: Review this adapter and the separately qualified existing-source composer extension, then select
      actual consumer artifact adoption.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/151
    - https://github.com/egohygiene/relay/issues/150
    depends_on: []
state:
  base:
    revision: 05bf31cc932213143fbaa8ba000c78832e8c479d
    ref: refs/heads/main
    verified_at: '2026-12-10T05:47:08Z'
  candidate:
    branch: feat/150-health-report-adapter-20261210
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-10T05:47:08Z'
    default_branch_revision: 05bf31cc932213143fbaa8ba000c78832e8c479d
    issue_state: open
    pull_request_state: not-applicable
    notes: Current main remains05bf; issue150 remains open. Existing drafts215/216/217 are separate roadmap/cohort
      work. This adapter has no PR at checkpoint time. Functional7a4d is frozen;97fb adds qualification documentation
      only.
  parallel_changes:
  - provider: github
    id: egohygiene/relay#215
    url: https://github.com/egohygiene/relay/pull/215
  - provider: github
    id: egohygiene/relay#216
    url: https://github.com/egohygiene/relay/pull/216
  - provider: github
    id: egohygiene/relay#217
    url: https://github.com/egohygiene/relay/pull/217
review:
  status: partial
  reviewed_at: '2026-12-10T05:47:08Z'
  reviewed_by: Codex
  evidence:
  - command: Fourteen focused native report controls and25 existing Health renderer tests
    outcome: passed
    observed_at: '2026-12-10T05:47:08Z'
    notes: Public poison/path/hash exclusion, source/tree/policy/executable mismatches, stale/future/skipped/failure
      states, captured-byte replay, schema/stdlib tampering and unchanged Health semantics.
  - command: Actual f26 native executable on exact current EgoLint/Mantle sources; common alpha.2 normalization
      and Health rendering
    outcome: passed
    observed_at: '2026-12-10T05:27:06Z'
    notes: EgoLintc1c observe0/clean0; Mantle9b2 observe0/enforce1 retain222findings and samepolicy. Original
      source/tree/clean/index and generation clocks preserved; score remains null. Matching findings fragment
      is not full-page byte identity.
  - command: Strict a725 continuity formats/three negative controls/twelve headings/budgets and diff whitespace
    outcome: passed
    observed_at: '2026-12-10T05:47:08Z'
    notes: Pre-PR checkpoint validation.
  - command: Hosted producer collection/upload, full fault matrix, matching Empathy regression, broad CI and
      live publication
    outcome: not-run
    observed_at: '2026-12-10T05:47:08Z'
    notes: These remain separate owner/consumer acceptance; local source/canary evidence is not provider attestation.
  environment_limitations:
  - Linux native debugbinary665032db differs from historical release86896a31; no binary identity or other-platform
    claim.
  - Two checksum-locked missing crates were fetched before the successful locked offline build using existing
    caches.
  - Legacy Health lock and OSV/MegaLinter/Scorecard admission remain byte-identical.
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

Use canonical EgoLint native reports through the existing Health model. User/runtime instructions, scoped rules, live state and exact owner contracts precede this checkpoint.

## Resume protocol

Read the adapter, explicit profile lock, closed schema and dated canary receipt. Recheck current provider state and independently authenticate caller selections before actual artifact adoption.

## Current objective and success conditions

Admit source-bound canonical native EgoLint reports into the existing independent Health facets.

## State snapshot

Main05bf and open150 were verified at this checkpoint. Functional7a4d and documentation97fb prepare this candidate; its containing revision and future PR remain null. Existing drafts215/216/217 retain their own scopes.

## Completed and material changes

Adds one explicit native report bridge and unchanged canonical report schema capsule. Public30 admission precedes report inspection; source/tree/clean/policy/executable selections are checked independently. Two existing Health facets retain adoption metadata and partial inventory. Legacy lock and summary adapters remain unchanged.

## Validation and review evidence

Fourteen new controls plus25 existing Health renderer checks pass. Actual EgoLint/Mantle native source canaries preserve source/index and reports; Mantle observe0/enforce1 retain222 findings. Common normalization and rendered findings posture pass, with null score and original clocks. Strict continuity checks pass.

## Blockers, risks, unknowns, and deferred work

Hosted collection/artifacts, matching Empathy regression, full fault matrix, broad CI, publication and other platforms remain unqualified. The adapter does not sign or authenticate a hosted producer from report claims. Local source-builder integration belongs151.

## Next dependency-ready work

Review this adapter with the151 canonical source-plan extension. Retain exact original producer inputs and separately qualify actual consumer artifact delivery and deployment.

## Parallel changes and reconciliation

Relay215 covers existing Roadmap acceptance,216 the manual consumer and217 the next-cohort fixture.151 is being prepared as a dependent source slice. Reconcile root handoffs semantically before later merges.

## Privacy and redaction

Raw finding prose, paths, configuration sources, actor strings, process logs and signed URLs remain outside public projections/source. Only admitted public identities, finite metadata and retained integrity hashes enter the receipt.

## Handoff update protocol

Recheck mutable provider facts immediately before PR changes. Validate exact closed contracts, real date-time/URI formats, three negative controls, twelve headings and fixed budgets after domain checks.

## Compaction and supersession

Git, issue150 and the bounded receipt preserve history. Replace this operational checkpoint for the next candidate; native local qualification does not close the broader Health or publication campaign.
