---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-08T04:39:33.529433Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Connect one genuine normalized public snapshot seed to the existing registered artifact-only Relay
    workflow.
  includes:
  - Explicit default-compatible site/snapshot-seed/fleet invocation modes, bounded read-only carrier gates,
    ordinary snapshot and fleet uploads.
  - Exact existing action pins, actual retained seed/provider receipt, source clocks and native normalization
    replay.
  excludes: &id001
  - No merge, release, Pages upload, deployment, private/cross-organization lookup or new default-branch write.
  - A first seed has no prior Compare baseline; two-snapshot/live Compare and full152 acceptance remain open.
  - Candidate-branch artifacts cannot qualify the website canonical-main producer requirement; no guard relaxation.
  - Existing eight catalog findings and106/33 current reference/fleet publication gates retain their original
    proof clocks.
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
  - docs/evidence/snapshot-seed-provider-success-2026-12-08.json
work:
  objective: Connect one genuine normalized public snapshot seed to the existing registered artifact-only
    Relay workflow.
  success_conditions:
  - Default site workflow remains equivalent; unsupported/private/untrusted artifact mode fails before checkout.
  - A manual seed uses actual native source, one run clock and real ordinary snapshot/receipt uploads; no
    invented provider identity.
  - Fleet transport reuses exact retained inputs while publication and canonical-main qualification remain
    separate.
  active_issue:
    provider: github
    id: egohygiene/relay#152
    url: https://github.com/egohygiene/relay/issues/152
  next:
    kind: action
    id: qualify-ordinary-fleet-from-retained-seed
    description: Root selects the exact genuine retained seed in the native fleet plan, reviews it and dispatches
      the existing read-only fleet mode; preserve the separate canonical-main website gate.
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
    observed_at: '2026-12-08T04:39:33.529433Z'
    default_branch_revision: 5af71bda51fd5ae72996b591f7a460c966f462d2
    issue_state: open
    pull_request_state: draft
    notes: PR198 is verified open/draft at ed18ef48da6a943c50ff4797a2b41da9d1755d99 on the existing db246
      parent. Actual retry 47986805057/1 at ed18 succeeded and uploaded a three-file snapshot plus separate
      receipt. Prior failed attempt 47986156604/1 remains unchanged. This documentation refresh leaves its
      own candidate revision null; no main merge or publication occurred.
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
  reviewed_at: '2026-12-08T04:39:33.529433Z'
  reviewed_by: Codex
  evidence:
  - command: python -m unittest discover -s tests -p test_repository_intelligence_artifact_modes.py
    outcome: passed
    observed_at: '2026-12-08T04:26:54.928652Z'
    notes: Eight local controls now include the actual native output-directory contract; the failed old path
      is rejected and corrected workflow path accepted.
  - command: python -m unittest discover -s tests -p test_repository_intelligence_workflow.py and test_repository_intelligence_workflow_gates.py
    outcome: passed
    observed_at: '2026-12-08T04:16:38.357119Z'
    notes: 12 existing contract methods plus seven exact authority/order/failure controls.
  - command: python scripts/validate_actions.py
    outcome: failed
    observed_at: '2026-12-08T04:16:38.357119Z'
    notes: Same eight preexisting SPDX/discovery findings; no new mode permission/catalog finding.
  - command: Actual registered workflow run 47986156604/1 and jobs/log/artifact inspection
    outcome: failed
    observed_at: '2026-12-08T04:26:54.928652Z'
    notes: Policy/checkout passed; native output-layout guard rejected the missing intelligence suffix before
      normalization. Zero artifacts; failure is preserved separately from the successful corrected-source
      retry.
  - command: Actual run 47986805057/1, provider ZIP bytes and native db246 Compare/retention replay
    outcome: passed
    observed_at: '2026-12-08T04:39:33.529433Z'
    notes: Snapshot 16135970225 and independent receipt 16135561811 hashes/sizes match GitHub; strict manifest,
      real clock intervals and native normalization equality pass. One retained seed; expected missing baseline
      and record_status unknown remain truthful.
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

Base db2469f is the open identity/visual parent, not current main 5af71bd. PR198 is verified open/draft at ed18. Actual run 47986805057/1 succeeded at that source with snapshot 16135970225 and separate receipt 16135561811. The prior c264 failure is preserved. This documentation refresh leaves its own revision null.

## Completed and material changes

The existing registered workflow adds explicit Relay-only artifact modes while its default generate job/input/concurrency contract is preserved. A no-authority policy validates mode, public carrier, event and 1..90-day retention before checkout and captures one actual UTC clock. Seed pins the existing immutable native builder/Compare; fleet forwards a closed invocation to its existing action. Real upload IDs/digests are required for success. No new registry or normalizer exists.

## Validation and review evidence

Eight mode/input controls, 12 prior workflow methods and seven failure/permission methods pass. Default generate parses equal to its parent except its mode condition; dispatch remains within 25 inputs. Catalog retains exactly eight existing findings. Actual ZIP/provider digests, strict manifest/formats, source/run/clock bindings and native db246 normalization replay pass; see the bounded successful-provider evidence. Strict continuity and local links are verified separately.

## Blockers, risks, unknowns, and deferred work

One actual retained seed is proven; fleet provider acceptance is separate. The first failed run and corrected-source retry retain distinct sources and clocks. Source observation is 2026-12-08T04:28:27Z. Compare remains unavailable because no baseline was selected. Canonical record_status remains unknown: Git/history are fresh partial; seven domains are uncollected. Complementary Hygiene public admission is not embedded in the snapshot manifest. Candidate-branch artifacts do not satisfy the website default-branch selector. No deployed UI, live Compare, recovery, release, private/multi-org, full AT or parent acceptance is claimed. Existing 106/33 and prior publication clocks remain separate.

## Next dependency-ready work

Root selects snapshot 16135970225 from actual run 47986805057/1 in the exact native fleet plan, reviews the data-only invocation and dispatches the existing fleet mode. Preserve original snapshot/source clocks and unknown/partial states; canonical-main website integration remains gated.

## Parallel changes and reconciliation

Parent197 supplies identity/visual source. Relay153 owns the exact-plan invocation and native fleet action. Website27 consumes retained outputs only through its existing main-bound producer and organization publisher; navigation/directory work remains independent.

## Privacy and redaction

Only public-safe source/contract identifiers and bounded evidence are recorded. No tokens, signed URLs, private names/counts, raw protected plan or machine paths are retained.

## Handoff update protocol

After actual domain/provider validation, refresh this compact checkpoint with exact stage-specific source/run/artifact proof and remaining gates. Revalidate schema, formats, headings, size and links before PR update.

## Compaction and supersession

Git and the canonical guides retain prior history. This replaces the active identity/visual handoff for this branch without rewriting its dated evidence or human approval state.
