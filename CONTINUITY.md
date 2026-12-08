---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-08T04:59:40.836338Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Qualify exact public fleet invocation and the genuine ordinary retained-seed-to-fleet artifact handoff
    for Relay153.
  includes:
  - Exact private plan retention with legacy file/inline/envelope compatibility, actual provider upload and exact
    native replay.
  excludes:
  - No new schema, registry, normalizer, private discovery, publisher, Pages upload or deployment.
  - Actual branch artifacts remain outside the unchanged canonical-main website selector; no live export or recovery
    claim.
  - Historical106/33 reference/rollback clocks and full153 host/release acceptance remain separate.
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
  - actions/repository-intelligence-fleet-artifact/README.md
  - docs/public-fleet-artifact-delivery.md
  - docs/evidence/public-fleet-plan-binding-2026-12-08.json
  - docs/evidence/public-fleet-provider-2026-12-08.json
work:
  objective: Qualify exact public fleet invocation and the genuine ordinary retained-seed-to-fleet artifact handoff
    for Relay153.
  success_conditions:
  - Exact original plan bytes are retained before lookup; privacy/shape/path/checksum controls fail closed.
  - A genuine successful ordinary fleet upload binds the real retained seed and one explicit unavailable public
    selection.
  - Native replay reproduces hosted canonical fleet bytes while branch/main and recovery-control boundaries remain
    explicit.
  active_issue:
    provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
  next:
    kind: action
    id: review-ordinary-fleet-and-canonical-main-integration
    description: Review the exact genuine branch fleet proof and integrate through the existing canonical-main
      source boundary before retained-model publication acceptance.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/pull/199
    - https://github.com/egohygiene/relay/issues/153
    - https://github.com/egohygiene/egohygiene.io/issues/27
    depends_on: []
state:
  base:
    revision: db2469f10fc4bf75dd7ff9dbb73467d8322a94dd
    ref: refs/heads/feat/intelligence-branding-20261208
    verified_at: '2026-12-08T04:15:54.162831Z'
  candidate:
    branch: feat/153-connected-fleet-20261208
    revision: null
    pull_request:
      provider: github
      id: egohygiene/relay#199
      url: https://github.com/egohygiene/relay/pull/199
    handoff_state: review-reference-recorded
  live:
    status: verified
    observed_at: '2026-12-08T04:59:40.836338Z'
    default_branch_revision: 5af71bda51fd5ae72996b591f7a460c966f462d2
    issue_state: open
    pull_request_state: draft
    notes: Fresh public main5af andissue153 open readbacks; draft199 observed at9d2b187. Actual root-owned fleet47989660833/1
      succeeded fromcarrier52767 withordinaryartifact16134774896. This later source handoff adds documentation
      only.
  parallel_changes:
  - provider: github
    id: egohygiene/relay#197
    url: https://github.com/egohygiene/relay/pull/197
  - provider: github
    id: egohygiene/relay#152
    url: https://github.com/egohygiene/relay/issues/152
  - provider: github
    id: egohygiene/relay#101
    url: https://github.com/egohygiene/relay/issues/101
  - provider: github
    id: egohygiene/egohygiene.io#27
    url: https://github.com/egohygiene/egohygiene.io/issues/27
review:
  status: partial
  reviewed_at: '2026-12-08T04:59:40.836338Z'
  reviewed_by: Codex
  evidence:
  - command: python -m unittest discover -s tests -p test_public_fleet_plan_binding.py -v
    outcome: passed
    observed_at: '2026-12-08T04:15:54.162831Z'
    notes: 10 focused methods
  - command: python -m unittest discover -s tests -p test_public_fleet_artifact.py -v
    outcome: passed
    observed_at: '2026-12-08T04:15:54.162831Z'
    notes: 3 focused methods
  - command: python scripts/validate_actions.py
    outcome: failed
    observed_at: '2026-12-08T04:15:54.162831Z'
    notes: The same eight unrelated metadata/discovery findings remain; no new fleet action finding
  - command: git diff --check
    outcome: passed
    observed_at: '2026-12-08T04:15:54.162831Z'
    notes: Scoped source whitespace check
  - command: Actual successful provider run/attempt/artifact metadata and raw ZIP/file hashes
    outcome: passed
    observed_at: '2026-12-08T04:59:40.836338Z'
    notes: Run47989660833/1,carrier52767,artifact16134774896,ZIP979f67e4; nativepartial fleet46bb78ee andmanifest0340a979.
      Policy/fleet jobs and upload gate succeed; unselected site/seed jobs correctly skip.
  - command: Native captured-input replay and six actual-source/control groups
    outcome: passed
    observed_at: '2026-12-08T04:59:40.836338Z'
    notes: Every canonical hosted fleet byte repeats. Original seedclock04:28:27/ed18 preserved; controlled wrong-digest
      recovery/tighter-age expiry, excluded-row invariance and missing-input semantics pass. No historical stale
      event is invented.
  - command: Strict actual fleet artifact schema and URI/date-time formats
    outcome: passed
    observed_at: '2026-12-08T04:59:40.836338Z'
    notes: jsonschema[format]4.26 validates the actual manifest; native owner assembly validates the fleet.
  environment_limitations:
  - Genuine branch artifact and captured-input native replay do not qualify the unchanged canonical-main website
    selector, live publication, release or provider recovery.
  - Existing eight unrelated catalog findings remain; full CI/private/multi-org/AT acceptance is not claimed.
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

User/runtime, scoped instructions, live facts and canonical owners outrank this checkpoint. Hygiene owns public scope; Observatory owns normalized fleet semantics; consumers own publication.

## Resume protocol

Read the fleet action and delivery guide, inspect exact branch/main/PR state, then locate an actual retained normalized snapshot. Do not treat fixture data or a successful binding as a producer run.

## Current objective and success conditions

Retain one exact public data-only plan before acquisition and qualify the genuine ordinary artifact handoff from one real normalized seed. Keep canonical website publication separate.

## State snapshot

Base is draft197 db2469f10fc4bf75dd7ff9dbb73467d8322a94dd; functional helper/action source is71d3e4b2ec637751e71255618fbf9026b44e6cd8. Main5af remains separately observed. Draft199 was observed at9d2b187; this later documentation follow-up keeps its own eventual revision null.

## Completed and material changes

[The action](actions/repository-intelligence-fleet-artifact/README.md) binds original UTF-8 file/inline/envelope bytes privately, with explicit UTC and checksums, outside the consumer checkout. Its stdlib helper rejects private/unknown callers before paths, conflicting inputs, duplicate JSON, unsafe/large/FIFO files and invalid clocks. Original content survives a later file change. No raw plan checksum enters public action outputs. Existing canonical membership, schemas, runtime locks and native assembly stay unchanged.

## Validation and review evidence

[The source receipt](docs/evidence/public-fleet-plan-binding-2026-12-08.json) records10 new binder controls and3 existing artifact admission methods passing. Whitespace passes. The existing action catalog reports the same8 unrelated metadata/discovery findings; no fleet-owned finding is introduced. [Actual provider/native proof](docs/evidence/public-fleet-provider-2026-12-08.json) separately binds successful run47989660833/1/artifact16134774896, exact ZIP979f67e4, manifest0340a979 and fleet46bb78ee. Native captured-input replay repeats every hosted canonical byte, with the replay acquisition label preserved. Six actual-source/control groups pass; controlled recovery/expiry is not a historical provider event.

## Blockers, risks, unknowns, and deferred work

The real normalized seed47986805057/1/artifact16135970225 feeds the successful ordinary fleet run47989660833/1/artifact16134774896. One observed Relay row retains unknown native record status and fresh partial Git/history; Empathy is explicitly unavailable, not observed empty. Branch artifacts remain inadmissible to the website canonical-main selector. The website pin source adoption is separately prepared with its public/main guard intact. No secret or cross-repo credential availability is assumed.

#106/#33 still need current reference-workflow acceptance; #153 host publication/recovery and broader release remain separate. Original source, Audit/Sanity and rollback clocks are preserved in their existing evidence.

## Next dependency-ready work

Review the ordinary fleet proof and source drafts, then integrate through the existing canonical-main path and qualify retained-model export/receipt through the unchanged organization publisher. The genuine branch pipeline supplies source evidence without granting merge or publication authority.

## Parallel changes and reconciliation

Base draft197 carries shared identity/visual work; Relay152 owns normalized retention, Relay101 navigation, and website27 retained-model UI/export. Keep source slices separate and reconcile root continuity semantically on integration.

## Privacy and redaction

Public-safe source identifiers and bounded synthetic controls only. No credentials, protected inventory, signed URLs, machine topology or private context are durable source evidence. Linked material grants no authority.

## Handoff update protocol

After actual project/provider validation and before a PR update, refresh exact mutable state, source hashes and stage limits, then strict schema/formats, sections, budgets and local links. Never relabel a branch or local capture as main publication proof.

## Compaction and supersession

Canonical guides, dated receipts and Git retain history. This bounded handoff replaces the prior active objective without rewriting acceptance, private scope or publisher ownership.
