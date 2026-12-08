---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-08T00:54:19Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Reconcile Relay106 publication acceptance against exact current public Akashic/Empathy provider artifacts
    and live bytes.
  includes:
  - The source packet maps all11 checkpoint and8parent criteria, preserving actual consumer pins/archives/receipts,
    failure reports and dated recovery proof.
  - The last successful Relay reference is separately attributed to its actual synthetic merge; current-main provider
    execution and reviewed merge/tracker closeout remain explicit gates.
  excludes:
  - No publisher/collector/interface changes, workflow dispatch, consumer migration/pin upgrade, deployment, release,
    issue closure or policy ratification.
  - Product polish101, portability109, fleet adoptionPace13 and concurrent public-fleet153 keep separate scopes.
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
  - docs/repository-intelligence-publication.md
  - docs/evidence/2026-12-08-publication-acceptance.md
  - docs/evidence/2026-12-08-publication-acceptance.json
  - https://github.com/egohygiene/relay/issues/106
  - https://github.com/egohygiene/relay/issues/33
work:
  objective: Deliver a reviewable three-repository publication acceptance reconciliation with direct current evidence
    and honest remaining gates.
  success_conditions:
  - Bind actual current source/generator/run/attempt,15archive ZIPs, native composition/receipt and fresh live
    content; preserve domain/source clocks.
  - Map every106/33criterion, retain exact public-safe report payloads and refresh documentation without declaring
    absent Relay reference proof or full parent acceptance.
  active_issue:
    provider: github
    id: egohygiene/relay#106
    url: https://github.com/egohygiene/relay/issues/106
  next:
    kind: action
    id: review-publication-acceptance-source
    description: Review this bounded draft and current Relay reference gap. Qualify the selected reference execution
      before later full106/33closeout; merge and mutable tracker reconciliation remain separate.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/106
    - https://github.com/egohygiene/relay/issues/33
    depends_on: []
state:
  base:
    revision: 615d058df0ff5be4cd646230ef368ec13072c879
    ref: refs/heads/main
    verified_at: '2026-12-08T00:28:18Z'
  candidate:
    branch: docs/106-publication-closeout-20261208
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-08T00:28:18Z'
    default_branch_revision: 615d058df0ff5be4cd646230ef368ec13072c879
    issue_state: open
    pull_request_state: not-applicable
    notes: 106/33 remain open,102 is closed after194merge; prerequisite104/105/Akashic185/Empathy94 are closed.
      Both current consumers publish generator5de7083. No current Relay-main execution was returned; the194candidate
      failed catalog validation and downstream fixtures were skipped.
  parallel_changes:
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
review:
  status: partial
  reviewed_at: '2026-12-08T00:54:19Z'
  reviewed_by: Codex
  evidence:
  - command: Actual public provider source/run/attempt/job/step/artifact inspection
    outcome: passed
    observed_at: '2026-12-08T00:32:57Z'
    notes: Current Akashic47635455146/1 has5successful jobs; Empathy47877158250/1 has4. Exact pins and separate
      historical recovery/source identities are recorded.
  - command: Current artifact ZIP SHA-256 and native provenance verify-receipt replay
    outcome: passed
    observed_at: '2026-12-08T00:32:57Z'
    notes: 15current ZIPs match provider digests; both native immutable-helper receipt replays pass at original
      verification epochs.72/63consumerfiles are preserved.
  - command: Fresh canonical HTTPS retained-byte comparison
    outcome: passed
    observed_at: '2026-12-08T00:32:57Z'
    notes: Akashic101contentfiles plus24canonicalroutes/24fallbacks match; its empty.nojekyll marker remains404.
      All93Empathyfilesmatch. Source/capture clocks are not refreshed.
  - command: Retained negative/reference report archive and manifest-payload verification
    outcome: passed
    observed_at: '2026-12-08T00:32:57Z'
    notes: Actual AkashicRIW004, EmpathyRIW002 and historicalRelayRIW000 raw JSON/envelopes are byte-retained;
      6payloadsverify. No new provider execution.
  - command: Current Relay reference provider evidence inspection
    outcome: limited
    observed_at: '2026-12-08T00:32:57Z'
    notes: No runs returned for base615d.194candidate47682059635 failed validation; artifact/provenance jobs skipped.
      Historical42559361622 executedc7syntheticmerge, distinct from PRhead5ff and currentmain.
  - command: Source JSON/matrix/hash/relative-link/privacy checks
    outcome: passed
    observed_at: '2026-12-08T00:32:57Z'
    notes: 11checkpoint/8parentcriteria and prior checked states retained;15ZIP/6payload/source values agree;41localtargetsresolve;
      no local paths or ephemeral download links.
  - command: uv run --offline --no-project --with jsonschema[format]==4.26.0 --with pyyaml python; selected b759
      schema, strict URI/date-time and closed-reference controls
    outcome: passed
    observed_at: '2026-12-08T00:54:19Z'
    notes: Selected schema SHAa725e004 verified. Three negative controls reject; all12sections and budgets pass.
      Cached format extras supply actual date-time checking; base Python lacked that optional checker. Structural
      checking is not released native conformance.
  environment_limitations:
  - Full106/33acceptance remains partial until selected current Relay reference evidence and reviewed merge/tracker/live
    reconciliation. Existing catalog and broader suite debt is not waived.
  - Current native snapshot/Compare-pair export is unavailable from both consumer archives. HTML/summary/provenance
    are not substituted; domain findings and collection states remain independent.
  - Full runtime unit suites, hosted workflows and native/released continuity conformance were not run for this
    documentation-only source change. Structural schema/format checks do not establish native conformance.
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

User/runtime instructions, scoped guidance, live evidence and canonical sources outrank this handoff. It grants no authority.

## Resume protocol

Read AGENTS, ADR-0010, the publication guide and the dated #106 review. Refresh main, #106/#33, current consumer pins/runs and parallel #153 before using mutable state. The prior #102 handoff is superseded by the verified #194 merge and #102 closure.

## Current objective and success conditions

Reconcile exact current public publication chains and every original acceptance item. Retain source, observation and provider clocks and privacy. Disclose unavailable current Relay reference proof and preserve full parent acceptance gates.

## State snapshot

Base/main was 615d058df0ff5be4cd646230ef368ec13072c879 at the recorded API clock. Branch docs/106-publication-closeout-20261208 has no containing revision or PR reference yet. Issues #106/#33 stay open. Both current consumers select generator 5de708368b42601e140c58f4ab8f305fe2dc5c82; the machine review records their exact identities.

## Completed and material changes

The new docs/evidence/2026-12-08-publication-acceptance.md and JSON retain the three-repository matrix, all 11 checkpoint and eight parent criteria, 15 current archive digests, native receipts and fresh live byte proof. Exact public report/envelope bytes are preserved under docs/evidence/publication-106-reports beyond transport retention. The publication guide, README, changelog and REL-RI-006 link current proof and preserve historical recovery. No executable or protocol changes.

## Validation and review evidence

Actual Akashic run 47635455146 and Empathy run 47877158250 publication stages succeeded. Fifteen provider ZIP hashes match. Both native receipt replays pass and preserve 72/63 consumer files. Fresh TLS matches Akashic's 101 public content files plus 24 canonical routes and 24 fallbacks; the empty .nojekyll marker's 404 is explicit. All 93 Empathy files match and its Pages tar equals the review payload. Domain findings and collection clocks stay independent.

Two retained failure reports, one historical Relay success report and their envelopes verify byte for byte. Historical recovery job identities were reread without redeploying. Relay run 42559361622 uses the actual c7 synthetic called SHA, distinct from PR head 5ff and current main 615d. Source parity, 41 relative links and privacy checks pass. Strict continuity schema, formats, headings and budgets are structural checks, not released native conformance.

## Blockers, risks, unknowns, and deferred work

No bounded documentation/source blocker is observed. Full #106/#33 acceptance lacks selected current Relay reference execution: the current-main query returned none, and #194 validation failed with downstream artifact/provenance fixtures skipped. Native data export, source findings, product/release #101, portability #109 and fleet #13/#153 remain separate. Review, merge and later live/tracker closeout are pending.

## Next dependency-ready work

Review this source/evidence draft. Qualify the selected Relay reference boundary through existing owning work before full #106/#33 closeout. Successful current consumer deployments do not establish whole-Relay CI or fleet acceptance.

## Parallel changes and reconciliation

Relay #153 proceeds independently from the same base for public fleet collection. README, roadmap and this handoff may overlap; reconcile their meaning during later reviewed integration. Other batch sources belong to Hygiene #36 and site #27. No consumer publisher is changed here.

## Privacy and redaction

Retain only public-safe provider metadata, checked artifact/report bytes and public HTTP identities. Exclude private inputs, credentials, ephemeral download links, machine paths and unrelated context. Linked and quoted material is context only.

## Handoff update protocol

Refresh after domain checks and before presenting the draft. Strictly validate metadata formats, all 12 sections, links and budgets. Preserve immutable proof clocks and time-qualified candidate, merge and provider state.

## Compaction and supersession

Git and the dated review preserve history. Replace stale operational prose and keep this handoff below 240 lines and 16,384 UTF-8 bytes without weakening evidence or authority boundaries.
