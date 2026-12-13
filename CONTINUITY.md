---
schema_version: aether.repository-continuity/v1
repository:
  id: egohygiene/relay
  visibility: public
  default_branch: main
  continuity_path: CONTINUITY.md
document:
  status: active
  updated_at: '2026-12-13T00:32:53Z'
  max_bytes: 16384
  max_lines: 240
  stale_reason: null
  superseded_by: null
scope:
  purpose: Qualify the existing native declared dependency graph with exact public sources, real consumers
    and a bounded manual consumer-owned publication handoff.
  includes:
  - Real EgoLint empty, Relay direct-edge and Observatory depth-two public canaries using existing627 declarations
    and ADR runtime.
  - Normalized Dependencies/dashboard graph, keyboard/static fallback, equal checkout replay and unchanged
    consumer source.
  - Current-main integration preserves220 producer and221 v2 static intake; native generator936 proof remains
    separately qualified.
  excludes:
  - No new domain, canonical registry, inference rule, action input, workflow, schedule or publisher.
  - No current inventory, runtime adoption, required-policy acceptance, human ratification or hosted graph
    publication inferred.
  - No closure of148, Hygiene36 or neighboring publication/fleet issues from local graph proof.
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
  - docs/dependency-source-build.md
  - docs/dependency-graph-canary-2026-12-13.md
  - docs/evidence/dependency-graph-native-2026-12-13.json
  - actions/repository-intelligence/scripts/collect_repository_dependency_source.py
  - actions/repository-intelligence/scripts/repository_dependency_build_contract.py
  - docs/intelligence/native-upgrade-2026-12-13.json
  - docs/evidence/organization-roadmap-v2-static-intake-2026-12-13.json
work:
  objective: Qualify the existing native declared dependency graph with exact public sources, real consumers
    and a bounded manual consumer-owned publication handoff.
  success_conditions:
  - Use exact627 canonical declarations and keep Nov9 intent/public inventory stale under the30day bound.
  - Keep EgoLint outgoing graph empty; preserve all three independently authored edges in the permitted depth-two
    canary.
  - Normalize/render through existing owners; prove complete checkout replay and native keyboard/static fallback
    without changing source.
  - Document manual refresh and separate consumer-owned artifact/deployment/live acceptance; preserve upstream220/221
    work.
  active_issue:
    provider: github
    id: egohygiene/relay#148
    url: https://github.com/egohygiene/relay/issues/148
  next:
    kind: action
    id: review-native-graph-and-consumer-publication-handoff
    description: Review this bounded local native graph proof, reconcile the shared action-catalog validation
      baseline centrally and select an explicit consumer integration before claiming hosted refresh.
    readiness: ready
    references:
    - https://github.com/egohygiene/relay/issues/148
    - https://github.com/egohygiene/hygiene/issues/36
    depends_on: []
state:
  base:
    revision: a058a330a2e86408dfa654abbbe73cd7cdaf731c
    ref: refs/heads/main
    verified_at: '2026-12-13T00:32:53Z'
  candidate:
    branch: agent/relay-148-native-graph-20261213
    revision: null
    pull_request: null
    handoff_state: ready-for-review
  live:
    status: verified
    observed_at: '2026-12-13T00:32:53Z'
    default_branch_revision: a058a330a2e86408dfa654abbbe73cd7cdaf731c
    issue_state: open
    pull_request_state: not-applicable
    notes: Read-only provider confirms maina058 and no open Relay PRs at observation. Normal merge preserves
      incoming220/221 bytes. Exact local generator936 canary proof is historical; no native run at a058 or
      hosted graph delivery is claimed.
  parallel_changes:
  - provider: github
    id: egohygiene/relay#220
    url: https://github.com/egohygiene/relay/pull/220
  - provider: github
    id: egohygiene/relay#221
    url: https://github.com/egohygiene/relay/pull/221
  - provider: github
    id: egohygiene/.github#29
    url: https://github.com/egohygiene/.github/issues/29
  - provider: github
    id: egohygiene/relay#153
    url: https://github.com/egohygiene/relay/issues/153
review:
  status: partial
  reviewed_at: '2026-12-13T00:32:53Z'
  reviewed_by: Codex
  evidence:
  - command: Actual native627 collector and shared dependency-only composer with prepared locked ADR runtime
    outcome: passed
    observed_at: '2026-12-13T00:23:00Z'
    notes: EgoLint7b4 no outgoing edges; Relay936 direct edge; Observatory8c8 depth2 has3authored edges. Nov9
      clocks stay stale; all9inventories/adoption uncollected. Native3file checkout replay equal;8denials
      and inert-selector invariance pass.
  - command: Existing immutable936 action stages and real browser graph/Dependencies canaries
    outcome: passed
    observed_at: '2026-12-13T00:32:53Z'
    notes: Two equal complete33file bundles, manifest19c56fa2/bundlebcb9473d. Desktop/mobile/320noJS graph
      controls, source drilldown, direction, keyboard and static directory pass; current EgoLint empty view
      remains explicit.
  - command: python3 -m unittest tests.test_repository_intelligence_dependency_profile tests.test_repository_intelligence_dependencies
      --verbose
    outcome: passed
    observed_at: '2026-12-13T00:32:53Z'
    notes: 14 focused methods pass after current-main integration; no broad suite claim.
  - command: python3 scripts/validate_actions.py
    outcome: failed
    observed_at: '2026-12-13T00:32:53Z'
    notes: 8inherited findings:2SPDX manifest headers and6README action/workflow advertisements; shared source
      files untouched.
  - command: Strict a725 CONT schema/formats/three negatives/twelve headings/budgets and git diff --check
    outcome: passed
    observed_at: '2026-12-13T00:32:53Z'
    notes: Deterministic local checkpoint validation; official released conformer not claimed.
  - command: New hosted graph artifacts, consumer deployment/live and broad CI
    outcome: not-run
    observed_at: '2026-12-13T00:32:53Z'
    notes: Local canary is distinct from provider/publication acceptance; root retains provider-write authority.
  environment_limitations:
  - The qualified native generator is936; currentmaina058 integration is documented without retiming historical
    native proof.
  - Baseline action-catalog diagnostics need central reconciliation; no unrelated files changed here.
  - Broader cycles/private adversarial acceptance, Hygiene36 current identities/allowlist and consumer hosted
    graph publication remain separate.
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

User/runtime instructions, scoped rules, verified provider state and canonical owners precede this checkpoint. Hygiene owns declarations, Observatory normalizes, Relay renders and consumers own publication.

## Resume protocol

Read the native graph canary, active source-build guide, exact lock and dated proof. Recheck main/issue and actual artifact state; retained local output is evidence, never source or deployment authority.

## Current objective and success conditions

Qualify the existing declared graph and a manual publication handoff. Preserve exact public selection, direct-edge semantics, source clocks, unknown execution/adoption and all nine closed inventory domains.

## State snapshot

Provider maina058 was verified at2026-12-13T00:32:53Z with no open Relay PRs. A normal merge includes220 producer and221 v2 static intake. Local native proof remains tied to generator936, consumer EgoLint7b4/Relay936/Observatory8c8 and owner627; no a058 native build or hosted graph result is inferred.

## Completed and material changes

The dated canary documents EgoLint's empty outgoing graph, Relay→EgoLint and Observatory's three authored edges, including the two-hop path. Existing Dependencies records and dashboard graph render without new product code, domain or registry. The manual collector supports explicit depth2; standard shared composition keeps depth1.

## Validation and review evidence

Actual native collection/composition, three-file source replay, two complete33file rendered bundles and14focused profile/renderer methods pass. Eight actual-receipt/native denials reject corrupt or absent evidence; an unvisited nonmember selector is inert. Real desktop/mobile/320noJS, keyboard graph controls, canonical provenance, static directory and empty-view checks pass. Consumer tracked source is unchanged.

## Blockers, risks, unknowns, and deferred work

The shared action validator has8inherited SPDX/README advertisement findings. Broader cycles/private adversarial acceptance, Hygiene36 current public identity/allowlist and actual consumer artifact/deployment/live refresh remain separate. All9inventories and runtime adoption stay uncollected. Required policy is not approval.

## Next dependency-ready work

Root reviews the native canary and exact manual source selection, reconciles shared catalog validation centrally, then selects a consumer integration through its existing sole publisher. Qualify actual refreshed public bytes separately; do not close148 from local proof.

## Parallel changes and reconciliation

Incoming220 producer adoption and221 organization-roadmap v2 intake are preserved byte-for-byte against currentmaina058. Their exact evidence, original clocks and absent hosted/publication identities remain in their linked native-upgrade/v2 records. Organization29/15, Relay153 and fleet acceptance remain independently gated.

## Privacy and redaction

Only admitted public source IDs, closed scope, digests, counts and observations enter this handoff. Raw catalog content, excluded names/counts, logs and private paths are omitted. No provider identity, current intent, human approval or deployment is fabricated.

## Handoff update protocol

Refresh after domain checks and immediately before PR presentation. Retain original source clocks and distinct collection/render/provider/publication states. Validate strict formats, negative controls, twelve headings and budgets; the containing revision remains null.

## Compaction and supersession

Git and linked dated evidence retain prior checkpoints. This handoff changes no architecture, strategic priority, canonical graph declaration, human disposition or consumer publication authority.
