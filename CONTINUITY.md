---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-08T04:26:54.928652Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Connect one genuine normalized public snapshot seed to the existing registered artifact-only Relay workflow.
  includes:
  - Explicit default-compatible site/snapshot-seed/fleet invocation modes, bounded read-only carrier gates, ordinary
    snapshot and fleet uploads.
  - Exact existing builder/Compare and fleet action pins, source-clock separation, current local contract and failure
    controls.
  excludes: &id001
  - No merge, release, Pages upload, deployment, private/cross-organization lookup or new default-branch write.
  - A first seed has no prior Compare baseline; two-snapshot/live Compare and full152 acceptance remain open.
  - Candidate-branch artifacts cannot qualify the website canonical-main producer requirement; no guard relaxation.
  - Existing eight catalog findings and106/33 current reference/fleet publication gates retain their original proof
    clocks.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - ARCHITECTURE.md
  - DECISIONS.md
  - ROADMAP.md
  - .github/workflows/repository-intelligence.yml
  - docs/repository-intelligence-snapshot-seed.md
  - docs/repository-intelligence-compare-artifact.md
  - docs/repository-intelligence-snapshot-retention.md
  - https://github.com/egohygiene/relay/issues/152
  - docs/evidence/snapshot-seed-first-provider-attempt-2026-12-08.json
work:
  objective: Connect one genuine normalized public snapshot seed to the existing registered artifact-only Relay
    workflow.
  success_conditions:
  - Default site workflow remains equivalent; unsupported/private/untrusted artifact mode fails before checkout.
  - A manual seed uses actual native source, one run clock and real ordinary snapshot/receipt uploads; no invented
    provider identity.
  - Fleet transport reuses exact retained inputs while publication and canonical-main qualification remain separate.
  active_issue:
    provider: github
    id: egohygiene/relay#152
    url: https://github.com/egohygiene/relay/issues/152
  next:
    kind: action
    id: qualify-ordinary-snapshot-seed
    description: Review and push the candidate, then let root dispatch the existing read-only artifact workflow
      and inspect its actual run and ordinary uploads.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/152
    - https://github.com/egohygiene/relay/issues/153
    depends_on: []
state:
  base:
    revision: db2469f10fc4bf75dd7ff9dbb73467d8322a94dd
    ref: refs/heads/feat/intelligence-branding-20261208
    verified_at: '2026-12-08T04:16:38.357119Z'
  candidate:
    branch: feat/152-retained-seed-20261208
    revision: null
    pull_request:
      provider: github
      id: egohygiene/relay#198
      url: https://github.com/egohygiene/relay/pull/198
    handoff_state: review-reference-recorded
  live:
    status: verified
    observed_at: '2026-12-08T04:26:54.928652Z'
    default_branch_revision: 5af71bda51fd5ae72996b591f7a460c966f462d2
    issue_state: open
    pull_request_state: draft
    notes: Root reports PR198 open/draft atc264. Actual manual run47986156604/1 at that head passed policy/checkout
      and failed output-path validation before normalization; zero artifacts. This local correction has not been
      pushed or rerun.
  parallel_changes:
  - provider: github
    id: egohygiene/relay#197
    url: https://github.com/egohygiene/relay/pull/197
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
  - provider: github
    id: egohygiene/egohygiene.io#27
    url: https://github.com/egohygiene/egohygiene.io/issues/27
review:
  status: partial
  reviewed_at: '2026-12-08T04:26:54.928652Z'
  reviewed_by: Codex
  evidence:
  - command: python -m unittest discover -s tests -p test_repository_intelligence_artifact_modes.py
    outcome: passed
    observed_at: '2026-12-08T04:26:54.928652Z'
    notes: Eight local controls now include the actual native output-directory contract; the failed old path is
      rejected and corrected workflow path accepted.
  - command: python -m unittest discover -s tests -p test_repository_intelligence_workflow.py and test_repository_intelligence_workflow_gates.py
    outcome: passed
    observed_at: '2026-12-08T04:16:38.357119Z'
    notes: 12 existing contract methods plus seven exact authority/order/failure controls.
  - command: python scripts/validate_actions.py
    outcome: failed
    observed_at: '2026-12-08T04:16:38.357119Z'
    notes: Same eight preexisting SPDX/discovery findings; no new mode permission/catalog finding.
  - command: Actual registered workflow run47986156604/1 and jobs/log/artifact inspection
    outcome: failed
    observed_at: '2026-12-08T04:26:54.928652Z'
    notes: Policy and checkout passed; source collection failed before normalization because output lacked the required
      intelligence suffix. Compare/upload skipped; ordinary artifact count0. The new patch preserves the guard;
      retry remains not-run.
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

# relay continuity

## Purpose and precedence

User/runtime and scoped instructions, verified Git/provider facts and canonical owners outrank this handoff. It grants no merge or publication authority.

## Resume protocol

Read the seed guide, existing Compare/retention contracts and exact action pins. Refresh parent197, issue152 and the candidate before any provider operation.

## Current objective and success conditions

Connect one genuine normalized public snapshot seed to the existing registered artifact-only Relay workflow. Preserve ordinary uploads separately from canonical data, comparison and deployment.

## State snapshot

Base db2469f is the open identity/visual parent, not current main5af71bd. PR198 was created atc264; this correction leaves its own revision null. Actual manual run47986156604/1 failed before normalization and produced zero artifacts.

## Completed and material changes

The existing registered workflow adds explicit Relay-only artifact modes while its default generate job/input/concurrency contract is preserved. A no-authority policy validates mode, public carrier, event and1..90-day retention before checkout and captures one actual UTC clock. Seed pins the existing immutable native builder/Compare; fleet forwards a closed invocation to its existing action. Real upload IDs/digests are required for success. No new registry or normalizer exists.

## Validation and review evidence

Eight mode/input controls,12 prior workflow methods and seven failure/permission methods pass. The default generate job parses equal to its parent except its mode condition. Dispatch remains within25 inputs. Catalog validation retains exactly eight existing findings. Strict continuity/schema/formats and local links are verified separately.

## Blockers, risks, unknowns, and deferred work

The seed and fleet runtime pins must be available and reviewed before root dispatches. The first real attempt is preserved in the provider-attempt record: policy/checkout passed, then the existing output-layout guard rejected the missing intelligence suffix before normalization. The corrected workflow path is tested through that actual guard. A successful independent retry/artifact, native replay and chain proof remain pending. A candidate-branch artifact does not satisfy the website default-branch selector. No deployed UI, live Compare, recovery, release, private/multi-org, full AT or parent acceptance is claimed. Existing106/33 and older fleet/publication clocks remain separately authoritative.

## Next dependency-ready work

Root reviews and pushes this output-path correction, dispatches a new snapshot-seed attempt on the exact candidate ref, and records the real successful attempt and downloaded three-file artifact before selecting a fleet plan.

## Parallel changes and reconciliation

Parent197 supplies identity/visual source. Relay153 owns the exact-plan invocation and native fleet action. Website27 consumes retained outputs only through its existing main-bound producer and organization publisher; navigation/directory work remains independent.

## Privacy and redaction

Only public-safe source/contract identifiers and bounded evidence are recorded. No tokens, signed URLs, private names/counts, raw protected plan or machine paths are retained.

## Handoff update protocol

After actual domain/provider validation, refresh this compact checkpoint with exact stage-specific source/run/artifact proof and remaining gates. Revalidate schema, formats, headings, size and links before PR update.

## Compaction and supersession

Git and the canonical guides retain prior history. This replaces the active identity/visual handoff for this branch without rewriting its dated evidence or human approval state.
