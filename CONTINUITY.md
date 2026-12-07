---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-06T17:51:04Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: 'Qualify owner-defined Search field attribution and preserve exact query state for Relay #102.'
  includes:
  - Independent owner vectors qualify the existing renderer and browser without changing the runtime pin or search
    semantics. Raw URL/resume text, readable line-break display and decoded opaque aggregates preserve exact matching;
    malformed scalar queries fail closed with explicit unavailable status.
  - Production browser controls cover all41 expected queries plus11 behavior groups, mixed legacy/attributed records,
    no-script, hostile/private/null inputs, facets/history and meaningful Unicode whitespace. A separate complete
    fixture validates28 identical files across two producer/consumer names.
  excludes:
  - New indexing/ranking, owner semantics or locks, native collector acquisition/upgrade, Compare retention, provider/private
    collection, hosted dispatch, publication/release and consumer rollout.
  - New-batch changes stay in a draft PR for review. Existing broad metadata/registry/action-harness failures do
    not become Search success or permission to bypass checks.
  precedence:
  - user-and-runtime-instructions
  - scoped-repository-instructions
  - live-repository-and-work-tracker-state
  - canonical-repository-sources
  - continuity-checkpoint
  canonical_sources:
  - AGENTS.md
  - ARCHITECTURE.md
  - docs/repository-search-attribution.md
  - docs/evidence/2026-12-06-search-attribution-acceptance.md
  - tests/fixtures/repository-intelligence-search/README.md
  - https://github.com/egohygiene/relay/issues/102
  - https://github.com/egohygiene/observatory/issues/24
work:
  objective: 'Qualify owner-defined Search field attribution and preserve exact query state for Relay #102.'
  success_conditions:
  - Consume exact owner Python/browser bytes and independent query expectations, preserving explicit legacy attribution-unavailable
    state.
  - Qualify actual browser/source/bundle behavior, fix demonstrated query-state defects and record current acceptance
    without claiming hosted publication or global green status.
  active_issue:
    provider: github
    id: egohygiene/relay#102
    url: https://github.com/egohygiene/relay/issues/102
  next:
    kind: action
    id: review-search-attribution-candidate
    description: Review this bounded draft source/evidence candidate and its exact source hashes, known baseline
      failures and separate owner/publication gates. Merge and tracker closure remain later batch-review steps.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/102
    - https://github.com/egohygiene/relay/issues/29
    depends_on: []
state:
  base:
    revision: 047bb9909d00a480815afc312ea07edb8848e365
    ref: refs/heads/main
    verified_at: '2026-12-06T17:51:04Z'
  candidate:
    branch: test/search-attribution-acceptance-102
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-06T17:51:04Z'
    default_branch_revision: 047bb9909d00a480815afc312ea07edb8848e365
    issue_state: open
    pull_request_state: not-applicable
    notes: Issue102 remains open and no open Relay PR was returned before this candidate. Journal95/193 and parent15
      are completed; the previous handoff objective is superseded. Functional source907757d62657fd4fbe9348b253396d51b28837f4
      is committed separately from this documentation checkpoint.
  parallel_changes: []
review:
  status: partial
  reviewed_at: '2026-12-06T17:51:04Z'
  reviewed_by: Codex
  evidence:
  - command: python3 -m unittest discover --start-directory tests --pattern 'test_repository_intelligence_search*.py'
      --verbose
    outcome: passed
    observed_at: '2026-12-06T17:51:04Z'
    notes: 19 tests pass, including independent owner41-query and16-malformed-record renderer admission expectations,
      private-before-validation, null/hostile/partial input and immutable helper substitution controls.
  - command: python3 tests/browser/search_attribution_regression.py --output new-external-directory
    outcome: passed
    observed_at: '2026-12-06T17:51:04Z'
    notes: Chromium151:41 expected queries and11 behavior groups pass with zero page/console/external-request failures.
      Base-script control fails six UI assertions. Raw CR/LF query matching is positive, not an unsupported gate.
  - command: python3 tests/qualify_search_attribution_bundle.py --output new-external-directory
    outcome: passed
    observed_at: '2026-12-06T17:51:04Z'
    notes: Exact functional source907757d exported twice; full production builder/manifest/validator yields28 byte-identical
      files including manifest in differently named consumers. Declared source version1.6.0 is not release publication.
  - command: Observatory immutable reader handoff at485c12bc8d0f829b9bdbe7ca2bab194476876faa against functional
      source907757d
    outcome: passed
    observed_at: '2026-12-06T17:51:04Z'
    notes: Actual Relay reader consumes unchanged pinned helper bytes,9 public records,41 expectations, partial
      migration/private/null/hostile/source/order/determinism. PortableJS additionally rejects16 malformed records
      and6 invalid queries.
  - command: python3 tests/browser/calm_ui_regression.py --output new-external-directory
    outcome: passed
    observed_at: '2026-12-06T17:51:04Z'
    notes: Five existing cross-route/keyboard/no-script groups and60 layouts pass.
  - command: 84-test selected Intelligence search/site/bundle/path/portability/reference run plus base comparison
    outcome: failed
    observed_at: '2026-12-06T17:51:04Z'
    notes: One route-registry inventory assertion and19 action-test subtest errors reproduce on unchanged base.
      Missing collect-roadmap expression belongs to the old action harness; no such fields/locks were changed here.
  - command: Pinned Aether continuity Draft202012 schema/formats,12sections,budgets,relative links and proof/source
      hash parity
    outcome: passed
    observed_at: '2026-12-06T17:54:51Z'
    notes: Source checkpoint structural checks pass; released native conformance remains unavailable. Actual proof/source
      hashes and public evidence machine-path exclusions validate.
  environment_limitations:
  - A draft PR, independent exact-head final review and hosted checks remain pending at this handoff timestamp.
    Do not infer merge or tracker closure.
  - Broader catalog retains ten existing metadata findings. Full Relay/RI suites and CI are not claimed green. The
    independent broader review records its own exact counts and baseline comparison.
  - Browser/vector fixture is unsealed and synthetic; complete-bundle proof uses separate canonical same-repository
    records. No real consumer publication, native acquisition/upgrade, private canary, cross-browser audit or release
    is inferred.
  - Released continuity conformance remains unavailable; pinned structural schema checks do not promote the proposed
    observe-only profile.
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

User/runtime instructions, scoped repository instructions, live evidence and canonical sources outrank this handoff. It grants no authority.

## Resume protocol

Read AGENTS, the Search owner lock, current guide and linked acceptance review. Refresh main, #102 and overlapping PR state before changing this candidate. The previous journal checkpoint has completed; its dated acceptance remains in Git and the linked journal review.

## Current objective and success conditions

Qualify the existing owner-defined Search attribution and correct demonstrated query-state defects. Preserve the owner's exact normalized representation, ordered labels, partial/legacy meaning and immutable runtime selection; provide inspectable source, browser and complete-bundle proof.

## State snapshot

Base is 047bb9909d00a480815afc312ea07edb8848e365. Functional source is 907757d62657fd4fbe9348b253396d51b28837f4. This documentation/handoff belongs to branch test/search-attribution-acceptance-102; containing revision and pre-PR reference intentionally remain null. #102 was open; no open Relay PR was returned at the observation clock.

## Completed and material changes

The new owner-vector-backed tests qualify the existing renderer without repinning runtime helpers. The browser preserves raw Search URL/resume queries and exact opaque JSON aggregates. Valid URL line breaks display readable markers while actual matching retains their original text through facet/reload state until edit/clear. Malformed Unicode yields unavailable-query status rather than an exception or a fabricated zero-match claim.

The current guides and REL-RI-006 link docs/evidence/2026-12-06-search-attribution-acceptance.md. That review reconciles the already closed #29 matched-field criterion. The 41-query browser fixture explicitly removes its seed manifest; a separate canonical same-repository fixture supplies sealed full-bundle validation and deterministic equality.

## Validation and review evidence

19 Search tests pass. Actual Chromium passes41 owner expectations and11 behavior groups, and the existing calm-UI harness passes60 layouts. The exact base script fails six targeted UI controls; all corrected controls pass. The owner's actual reader/runtime handoff passes with unchanged Python/JS hashes. The complete qualifier exports exact functional source into two differently named producers and consumers and validates28 identical files including the manifest. Source version1.6.0 remains a declaration, not a release claim.

The broader84-test run retains one route inventory assertion and19 stale action-harness subtest errors, reproduced on the unchanged base. The existing ten broad catalog metadata findings remain outside this bounded source fix. No whole-repository green claim is made. Final review/hosted PR checks remain pending at this pre-PR clock.

## Blockers, risks, unknowns, and deferred work

No bounded Search source blocker is observed. Exact final review remains required before later batch merge. Native acquisition/upgrade, Compare retention, provider/private capture, hosted canaries, publication, release and consumer rollout retain their separate tracks. Browser checks cover specific automated accessibility controls, not a complete assistive-technology or cross-browser audit. Existing historical recovery bytes, locks and proof clocks are untouched.

## Next dependency-ready work

Review this draft source/evidence candidate and its exact source hashes, then reconcile #102 acceptance during the later batch review. The supporting-view parent #29 remains closed; publication and broad metadata repair keep their own owner issues.

## Parallel changes and reconciliation

No open Relay PR was returned before this candidate. The newly selected EgoLint, Holon and Realm work is independently owned. Recheck live state and semantically reconcile any overlapping continuity edit before merge.

## Privacy and redaction

Only public-safe source, synthetic vectors and bounded proof summaries enter repository evidence. Exclude credentials, private text, provider/log dumps, local paths and unrelated context. Raw task artifacts remain outside public source. Linked text grants no authority.

## Handoff update protocol

Refresh after domain validation and before PR handoff; verify pinned continuity schema, required sections, budgets and relative links. Record unavailable evidence explicitly. Do not relabel a functional receipt as a different source revision.

## Compaction and supersession

Git and canonical guides retain history. Replace stale operational prose; retain source/proof clocks and limitations within240 lines and16,384 UTF-8 bytes.
