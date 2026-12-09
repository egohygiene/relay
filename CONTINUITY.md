---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-09T08:45:57.770534+00:00'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Expose only existing finite public-safe fatal capture codes to diagnose hosted failures without rendering
    arbitrary exceptions or changing collection.
  includes:
  - Exact CaptureError type, exactly one built-in string argument and eleven existing finite error codes; unknown
    or malformed exceptions keep the original generic denial.
  - Unchanged capture, client, pager, source/privacy admission, output schemas, request budgets and exit behavior;
    existing script self-checksum records the new source.
  - Eight focused non-leak controls and fourteen existing pagination controls; current provider state and strict
    continuity remain separately qualified.
  excludes: &id001
  - Local source and mocked/invalid-input CLI checks only. The new diagnostic has no hosted execution or provider
    upload/publication evidence.
  - Both Identity eae hosted capture failures retain unknown historical subcauses. Failed seed attempts remain ineligible
    for Compare or fleet admission.
  - The previous Compare/pager native proofs retain original clocks. Genuine later Identity Compare, eligible artifacts,
    live bytes and recovery acceptance remain separate.
  - Broader suites and the eight existing package validation findings remain outside this narrow repair; no package
    cleanup or blanket validation pass is claimed.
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
  - actions/repository-intelligence-github-sources/action.yml
  - actions/repository-intelligence-github-sources/scripts/capture_github_sources.py
  - actions/repository-intelligence-github-sources/README.md
  - tests/test_repository_github_source_diagnostics.py
  - tests/test_repository_github_source_pagination.py
  - docs/evidence/capture-safe-diagnostics-2026-12-09.json
  - docs/evidence/compare-native-context-2026-12-09.json
work:
  objective: Provide a closed safe capture failure category for the next reviewed immutable-owner adoption while
    preserving all existing capture and consumer publication boundaries.
  success_conditions:
  - Only eleven existing codes can enter stderr; raw errors, tokens, URLs, multiline text, causes, context and subclasses
    are never rendered.
  - All helper bytes restore to exact 736 after replacing only main; all other functions/classes/imports/constants
    and selected runtime/UI/contracts remain unchanged.
  - Eight diagnostic and fourteen existing pager controls pass; success remains exit 0 and ordinary failure remains
    exit 3 with no usable handoff.
  - Local source qualification remains separate from root-owned upstream merge, coherent consumer pin adoption and
    a new whole-success producer.
  active_issue:
    provider: github
    id: egohygiene/relay#146
    url: https://github.com/egohygiene/relay/issues/146
  next:
    kind: action
    id: review-safe-diagnostics-and-adopt-exact-owner
    description: Review and merge the finite diagnostic, adopt the resulting immutable Relay owner coherently in
      the existing Identity publisher, then start a new actual capture/seed and diagnose only its observed code.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/146
    - https://github.com/egohygiene/identity/issues/98
    - https://github.com/egohygiene/relay/issues/152
    depends_on: []
state:
  base:
    revision: 7363ce0a0f9079e19a8b5de8cb3ebb6717d73c17
    ref: refs/heads/main
    verified_at: '2026-12-09T08:45:57.770534+00:00'
  candidate:
    branch: fix/146-safe-capture-diagnostics-20261209
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-09T08:45:57.770534+00:00'
    default_branch_revision: 7363ce0a0f9079e19a8b5de8cb3ebb6717d73c17
    issue_state: open
    pull_request_state: not-applicable
    notes: Main is exact 736; Relay 146/152 remain open and no open Relay PR was observed. Functional local source
      is 89adfd74c58c7235d3ad1634903fe767492355cd. No candidate provider operation or hosted run is claimed; containing
      self revision/PR are null.
  parallel_changes:
  - provider: github
    id: egohygiene/identity#98
    url: https://github.com/egohygiene/identity/issues/98
  - provider: github
    id: egohygiene/relay#152
    url: https://github.com/egohygiene/relay/issues/152
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
review:
  status: partial
  reviewed_at: '2026-12-09T08:45:57.770534+00:00'
  reviewed_by: Codex
  evidence:
  - command: Public repository/main, Relay 146/152 and open-PR API reads
    outcome: passed
    observed_at: '2026-12-09T08:45:57.770534+00:00'
    notes: Public main is 7363ce0a0f9079e19a8b5de8cb3ebb6717d73c17; both issues are open; no open Relay PR observed.
      No writes.
  - command: python3 -m unittest discover -s tests -p 'test_repository_github_source_*.py'
    outcome: passed
    observed_at: '2026-12-09T08:45:57.770534+00:00'
    notes: '22 controls pass: eight diagnostic and fourteen unchanged pagination cases. Fixed-code, token/URL/multiline/control-text,
      unknown/nonstring/multiarg/subclass, cause/context, real CLI and exit behavior are covered.'
  - command: Full helper byte reversal and AST comparison outside main
    outcome: passed
    observed_at: '2026-12-09T08:45:57.770534+00:00'
    notes: Replacing only main restores exact 736 source bytes. Every other top-level node is AST-exact. Capture,
      client, pager, mapping, parser and IO are untouched; only existing source self-checksum changes.
  - command: Strict a725 continuity schema/formats, three negative controls, twelve headings, budgets, links and
      whitespace
    outcome: passed
    observed_at: '2026-12-09T08:45:57.770534+00:00'
    notes: Required before final handoff; real invalid date-time, URI and unknown reference-key controls must reject.
      Candidate self revision and PR remain null.
  - command: New hosted diagnostic, native consumer seed and live Compare
    outcome: not-run
    observed_at: '2026-12-09T08:45:57.770534+00:00'
    notes: Root owns provider operations. Historical Identity eae auto48262040314/1 and manual48262775757/1 failed
      capture generically; subcause remains unknown. No failed pair is eligible.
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

# Relay safe capture diagnostics

## Purpose and precedence

User/runtime, scoped instructions, verified source/tracker facts and canonical owners outrank this handoff. Relay executes bounded capture; consumers retain publication authority and sibling contracts retain semantic ownership.

## Resume protocol

Read the capture action, source, focused tests and dated diagnostic proof. Recheck mutable main, source review and the exact consumer owner before execution. Preserve failed producer outcomes and original capture clocks.

## Current objective and success conditions

Expose an existing finite fatal failure category without logging arbitrary exception text. Preserve collection, hashes, public/source admission, native output semantics and failure exit behavior. Source qualification supplies no hosted acceptance.

## State snapshot

Public main `7363ce0a0f9079e19a8b5de8cb3ebb6717d73c17` is verified; Relay #146/#152 are open and no open Relay PR was observed at the metadata clock. Local functional source is `89adfd74c58c7235d3ad1634903fe767492355cd`. This containing documentation revision and its PR remain null.

## Completed and material changes

Only the capture CLI's existing main exception boundary changes. Exact `CaptureError`, one built-in string argument and eleven literal existing codes permit a fixed suffix; everything else retains the original generic denial. No exception string/repr, cause or context is rendered. Success remains 0 and ordinary failure remains 3.

Capture, client, pager, source/privacy guards, bounds, schemas, outputs, locks and all other executable source remain exact. The existing receipt's `capture_sha256` necessarily changes because it hashes the whole script; this binds new source rather than changing a receipt field or inventing provenance.

## Validation and review evidence

The [diagnostic proof](docs/evidence/capture-safe-diagnostics-2026-12-09.json) records 22 passing controls, including actual invalid-input CLI stderr/exit and malicious synthetic text. Replacing only main restores all original 736 helper bytes; every other AST node is exact. Strict schema with actual format negatives, twelve headings, budgets, links and whitespace are required before handoff.

## Blockers, risks, unknowns, and deferred work

The two Identity eae capture failures remain historically unexplained by the old generic message; unchanged local capture success does not establish their hosted cause. Failed producers supply no eligible Compare/fleet baseline. Original Compare/native/pager evidence and clocks remain in their existing records. Broader suites and eight preexisting package findings remain outside this repair.

## Next dependency-ready work

Root reviews and merges this source, then adopts the resulting exact immutable owner coherently in the existing Identity publisher. A new actual whole producer can expose only its observed failure category. Require whole producer success and exact retained artifact/lease before any baseline selection, followed by genuine second-source Compare and served-byte qualification.

## Parallel changes and reconciliation

The primary Identity agent holds consumer source edits until the reviewed upstream owner is known. Peer agents independently review non-leak behavior and the complete active resource closure. Root owns pushes, PRs, merges, dispatch and deployment; no child provider write is supplied here.

## Privacy and redaction

Retain only public identities, hashes, finite codes, bounded counts and clocks. Synthetic sentinel tests contain no credentials. Provider URLs, response bodies, headers, tokens, raw exception text, private paths and unrelated context stay absent from retained diagnostics and this checkpoint.

## Handoff update protocol

Refresh after the next authorized checkpoint, preserving actual source/provider clocks and unknown historical subcauses. Reconcile current source and exact consumer owner semantically. Validate strict a725 formats, three negative controls, twelve headings, links and budgets; leave containing self revision null.

## Compaction and supersession

Git and the dated proof preserve previous stages. ADR not required: privacy-safe diagnostic reporting within the existing capture/consumer contract adds no durable architecture, schema, authority, deployment or lifecycle disposition. Parent acceptance remains separate.
