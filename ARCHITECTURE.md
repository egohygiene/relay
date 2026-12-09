---
schema: aether.architecture-document/v1
id: relay-architecture
title: Relay Architecture
kind: architecture-document
version: 0.2.1
status: provisional
owners:
  - egohygiene
created: 2026-08-19
updated: 2026-09-28
governed_by:
  - architecture-architecture
depends_on:
  - relay-foundations
  - relay-system
related:
  - relay-purpose
  - relay-vision
  - relay-principles
  - relay-pillars
supersedes: []
---

# Relay Architecture

## Purpose and scope

Relay uses a layered, contract-driven architecture. This document owns structural boundaries, dependency direction, integration rules, and current-to-target evolution. Logical responsibilities remain canonical in [SYSTEM.md](SYSTEM.md).

## Layer model

1. **Intent and contracts** — identity, policy, specifications, schemas, and accepted decisions.
2. **Domain** — canonical concepts and pure domain behavior.
3. **Application** — planning, orchestration, use cases, and state transitions.
4. **Adapters** — filesystems, providers, frameworks, renderers, and external tools.
5. **Interfaces** — CLI, library, site, reports, generated artifacts, and automation contracts.
6. **Evidence** — tests, diagnostics, provenance, manifests, and health projections.

Dependencies point inward toward stable contracts and domain behavior. External details do not become canonical domain truth.

## Structural view

```mermaid
flowchart LR
  S1[Composite-action library]
  S2[Reusable-workflow library]
  S3[Contract metadata]
  S4[Security and permission tests]
  S5[Release and versioning]
  S6[Consumer examples]
  S7[Migration adapters]
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
  S5 --> S6
  S6 --> S7
```

The diagram is conceptual. [SYSTEM.md](SYSTEM.md) remains authoritative for responsibilities and implementation evidence determines current availability.

## Implemented v1 package topology

```text
actions/
├── artifact-budget/              # bounded size evidence and budgets
├── repository-intelligence/      # read-only collector, renderer, and internal workflow-evidence helper
├── repository-intelligence-deployment-provenance/ # consumer composition proof and deployment receipts
├── repository-journal/           # evidence-bound journal adapters and renderer
├── repository-continuity-preflight/ # pinned offline continuity adapter
├── repository-labels/            # governed label and PR metadata engine
├── stale-pull-requests/           # warning-first lifecycle plan and apply
├── normalize-repository-report/  # producer contract adapter
├── preserve-ci-report/            # bounded run-bound artifact evidence
├── publish-report-snapshot/      # guarded default-branch writer
├── validate-publication-site/    # host-neutral local publication proof
├── validate-release-bundle/      # profile and immutable evidence validation
├── verify-publication-pages/     # bounded remote byte proof
└── verify-release-plan/          # Aether intent and prepared-release proof

.github/workflows/
├── artifact-budget.yml           # read-only caller artifact normalization
├── repository-intelligence.yml   # reusable artifact orchestration
├── repository-journal.yml        # read-only no-billing journal core
├── repository-journal-copilot.yml # separately authorized agent adapter
├── repository-journal-dogfood.yml # scheduled/manual deterministic canary
├── continuity-preflight.yml      # reusable read-only continuity evidence
├── egolint-native.yml            # pinned native policy trial; EgoLint owns adoption semantics
├── continuity-preflight-dogfood.yml # Relay PR caller
├── repository-architecture-validation.yml # read-only architecture/ADR and diagram evidence
├── repository-architecture-dogfood.yml # manual Relay canary and required-mode denial
├── label-sync-plan.yml           # read-only label synchronization plan
├── label-sync-apply.yml          # reviewed label synchronization apply
├── pull-request-label-plan.yml   # untrusted-PR-safe metadata plan
├── pull-request-label-apply.yml  # trusted workflow-run metadata apply
├── stale-pull-requests.yml       # advisory-first stale lifecycle
├── publication-review.yml        # statically read-only byte review
├── publication-pages.yml         # authorized Pages deployment
├── release-artifact.yml          # profile-bound immutable release evidence
├── release-prepare.yml           # statically read-only release review
├── semantic-release.yml          # reviewed immutable publication handoff
├── validate.yml                  # pull-request and default-branch gate
├── dependency-review.yml         # pull-request dependency policy
├── automerge-dependabot.yml      # bounded trusted dependency updates
└── release.yml                   # Relay manual-dispatch dogfood caller

action-catalog.json               # public composite-action surface
workflow-catalog.json             # complete owner, authority, and failure inventory
catalog/ci-run-lifecycle.json     # cancellation classes and report retention
release-profiles.json             # versioned release artifact and rollback contract
catalog/repository-continuity-preflight.json
                                  # pinned, release-gated continuity input profile
catalog/repository-architecture-validation.json
                                  # pinned, advisory architecture-validation profile
examples/workflows/               # immutable-pin caller examples
```

The workflow catalog is the machine-readable authority boundary for every
current workflow. It records owner, purpose, audience, permissions, caller
parameters, timeout, concurrency, and failure semantics. CI rejects uncataloged
workflow files and unsafe dependency or trigger forms.

The Repository Intelligence builder never deploys Pages. Consumers compose its
output into their one authoritative site artifact. Relay owns the shared route
shell and static bundle assembly; Observatory owns the normalized public-safe
read model, and Holon owns the framework-neutral visual component vocabulary.
Relay accepts a snapshot only when its repository identity and represented
commit match the generated dashboard. Missing input remains an explicit
unavailable state, and browser-local resume state never becomes canonical
evidence.
The reusable artifact workflow resolves both the builder and its internal
workflow-evidence helper from the exact called Relay revision. Before checkout,
the helper validates the event, caller identity, bounded inputs, retention, and
artifact namespace. After every actionable stage it renders one closed,
allowlisted run report in an unpredictable runner-temporary directory; the
generic report preserver binds that report to repository, revision, run, and
retention before the workflow reasserts failure. Candidate content never
supplies executable control-plane code, a cache, secrets, write permission, or
Pages authority.
The deterministic Repository Intelligence build manifest travels inside the
generated artifact and binds the represented consumer revision, exact Relay
generator revision, contract versions, source epoch, routes, and canonical
payload digest. Consumer workflows retain sole composition and deployment
authority. They capture unrelated-route bytes before composition, verify the
manifest and non-clobber boundary afterward, and write deployment-specific
receipts outside the deployed bundle. Those receipts bind a workflow run and
attempt, environment, public URL, conclusion, published routes, aliases, and a
consumer-owned rollback point without changing the Relay bundle digest.
The `/roadmap/` composer treats declared roadmap roots as display chapters and
stable roadmap-step identities as durable fragments. It derives only inverse
navigation and exit-criteria presentation from the normalized view: readiness
and provider truth remain Observatory concerns, while `ROADMAP.md` remains the
canonical owner of intent. Long evidence drawers retain complete static HTML
and add browser-only windowing after enhancement.
The `/decisions/` composer retains Observatory order and normalized lineage,
then separates organization-scoped inheritance from repository-local authority.
ADR lifecycle and implementation state remain independent, optional absent
facets remain explicitly unprojected, and cross-view quest links resolve only to
stable generated fragments. Browser-enhanced comparison never creates a new
decision claim or replaces canonical ADR Markdown.
The `/journey/` composer preserves Observatory's chronological event order and
release boundaries. It reverses only explicit roadmap and ADR references for
cross-view navigation, classifies display lanes from entity kinds, and labels
events with no projected intent relationship as unclassified. Pull-request
merge events remain distinct from raw Git parent topology: branch names, commit
parents, paths, and causal explanations stay unavailable until a reviewed
public-safe contract supplies them. Browser replay and chapter comparison are
disposable local presentation state, while every static event remains present
for no-script, print, and assistive-technology access.
The tested Observatory and Holon boundaries are pinned in
[`repository-intelligence-siblings.v1.lock.json`](actions/repository-intelligence/contracts/repository-intelligence-siblings.v1.lock.json).

The experimental native roadmap collector reads exact Git objects, invokes
source-pinned EgoLint and Hygiene validation, and normalizes through the same
Observatory boundary. Its separate review envelope records uncollected domains
and always denies publication. Observatory #25 supplied the upstream partial-domain semantics. The separate
[native source-plan adapter](docs/repository-source-composition.md) uses the
supported ADR alpha.2 runtime to integrate Roadmap and compose it with Decisions
before normalization. It binds one source revision and explicit domain receipts,
rejects conflicts, and preserves uncollected domains. The historical roadmap
review profile remains pinned. Relay does not alter sibling views or invent
placeholder evidence; consumer acceptance remains pending. The [collector design](docs/repository-roadmap-collector.md) owns the
mapping, bounded compatibility intersection, runtime preparation and replay.

The [canonical ADR collector](docs/repository-adr-collector.md) reuses the same
local runtime preparation and safe-I/O helpers with an independent immutable
alpha.2 lock. It maps owner-defined ADR metadata into Hygiene entities, invokes
EgoLint source and coverage checks, and delegates normalization to Observatory.
Its local review envelope preserves incomplete migration and source findings.
The explicit `collect-adrs` build path admits only a fresh, complete, validated
canonical ADR inventory, retains all other domains as uncollected, and binds
source/pin/coverage evidence into the existing deterministic provenance. The
same native adapter serves local and action execution; the reusable workflow
acquires trusted runtime inputs separately from consumer source. Existing
alpha.1 external snapshots remain supported. Consumer source adoption and
publication acceptance remain separate gates under #115 and Identity #69.

The snapshot publisher is isolated as a
separate action because it requires `contents: write`; all other v1 action jobs
operate with read-only repository permissions.

## Repository journal boundary

The journal is a one-way evidence pipeline: bounded GitHub provider reads feed
a closed Relay evidence contract; an adapter creates a non-authoritative
candidate; Relay validates every candidate reference; and the checksum-pinned
Aether renderer produces the final Markdown and JSON. Evidence, candidate, and
rendered output remain separate inspectable artifacts.

The default reusable workflow admits deterministic, reviewed-manual, and
intentionally unavailable adapters. It has no Copilot permission and requires
no billing setup. The optional Copilot adapter lives in a separate reusable
workflow whose job alone may receive `copilot-requests: write`. Even there, a
checksum-bound preflight must confirm exact runtime, credential mode, policy,
permission, and billing acknowledgement before a single no-tool invocation.
No mode checks out consumer code, mutates provider state, or sends an external
notification.

Repository text and generated prose are untrusted data. Provider scans are
bounded per source and preserve empty, truncated, unavailable, and complete
states. Manual and Copilot prose must cite normalized record IDs, but semantic
review remains human authority. The pinned Aether `draft` lifecycle is reported
as upstream evidence rather than promoted into Relay-owned policy.

## Continuity preflight boundary

Relay owns execution and evidence normalization around the continuity contract;
it does not own checkpoint semantics, organization applicability, validation
rules, materialization, observation, or fleet rollout. The proposed profile
pins those sibling inputs and defines a closed request/result seam. The local
adapter runs the source-pinned validator offline inside an ephemeral checkout
copy; reusable workflow orchestration remains separate work.

The reusable workflow checks out the exact pull-request candidate without
persisted credentials, acquires EgoLint at the profile's immutable source SHA,
and resolves checksum-locked dependencies before switching execution offline.
It uploads only the bounded normalized result and never runs consumer code.

The adapter boundary requires explicit base/head evidence and retains
structural, declared-freshness, local-Git, and external-live states separately.
Evidence contains bounded findings and remediation only, never the free-form
checkpoint body. Unreleased inputs cap the profile at `observe`, and no
continuity result grants repository or provider write authority.

## Repository architecture validation boundary

Relay owns the local execution adapter and normalized evidence for repository
architecture checks. Hygiene remains the organization-policy authority,
EgoLint remains the validation-semantics authority, Holon remains the
materialization authority, and the consumer repository remains the authority
for its own contracts, decisions, and diagrams.

The proposed profile pins reviewed artifacts from all three sibling owners by
full commit SHA and SHA-256 digest. Closed request and result schemas preserve
adoption, visibility, coverage, provenance, truncation, and privacy states
without copying sibling rules into Relay. The experimental local adapter reads
bounded Git source into a fresh temporary repository, verifies a separately
prepared native runtime, and normalizes structured EgoLint output. It operates
offline after dependency acquisition, avoids consumer-code execution, and writes
only bounded reports and temporary data. Reusable CI must retain this boundary.

Repository-contract and architecture-record semantics are already exposed by
the pinned EgoLint source. Diagram discovery consumes the same bounded snapshot
under explicit roots and emits only source identities, digests, line ranges and
coverage metadata. It runs independently of native validator availability and
never evaluates includes, scripts or embedded assets. Complete source discovery
does not establish diagram validity: semantic validation stays unavailable until
reviewed format-owned backends are pinned under EgoLint #74. Unreleased inputs keep the
profile proposed and advisory-only. The refreshed EgoLint catalog consumes the
ratified Hygiene ADR policy under EgoLint #73. Relay preserves native diagnostics
and retains its catalog/profile compatibility guard. Consumer-declared legacy
coverage stays partial even when native validation passes; unknown, unavailable
or partial evidence cannot become conformance.
The experimental reusable workflow resolves its internal helper from the exact
called Relay revision, checks out caller data separately from pinned sibling
sources, and acquires locked dependencies before offline preparation/validation.
Its fresh-evidence receipt prevents pre-existing caller reports from becoming
current evidence. Closed run metadata and exact normalized adapter files enter
the #6 report lifecycle before bounded presentation and enforcement. Advisory
semantic findings remain warnings; execution and reporting failures remain
failures. Hosted acceptance and release are separate checkpoints.
The native acceptance matrix composes that same path through local #6 retention,
including fresh retry, cancellation and private evidence. A manual Relay caller
keeps its legacy canonical ADR adoption explicitly unknown. Neither synthetic
provider inputs nor a local manifest establish hosted artifact delivery; the
[acceptance guide](docs/repository-architecture-acceptance.md) separates those gates.

## Publication deployment boundary

Publication Pages preserves three owners instead of absorbing them into one
workflow:

1. The product repository owns source, native Make/Task commands, rendering,
   style, routes, and the complete staged static tree.
2. Beacon owns the renderer-neutral `beacon.publication-hub/v1` public catalog,
   lifecycle vocabulary, and complete sorted checksum contract.
3. Relay owns only CI review, authorization, deployment of exact reviewed bytes,
   and bounded remote verification evidence.

Neither reusable workflow checks out caller source or builds content.
`publication-review.yml` has a static read-only ceiling: it downloads the
caller's ordinary artifact, validates it, and uploads the exact accepted bytes
under a unique name. `publication-pages.yml` is deployment-only; it invokes the
read-only review surface, then its write-scoped job can download only that
reviewed artifact. It revalidates the tree digest before the GitHub Pages
boundary and again compares every deployed public byte. This keeps Antidote and
Reflector independently buildable when Beacon or Relay is unavailable.

Canonical and fallback endpoints must be normalized standard-port HTTPS public
DNS names. Redirects are manually bounded to the exact declared route on one of
those endpoints, DNS answers must be globally routable, response sizes are
bounded by reviewed local bytes, and evidence excludes bodies, headers, local
filesystem roots, and unverified workflow identity. The Actions job timeout is
the outer bound around platform DNS; application retries and reads have tighter
caps.

Relay v1.3.0 implementation references issue #38. Release publication and real
Antidote/Reflector migrations remain separate evidence gates, so the issue is
not closed by the implementation PR.

## Dependency rules

- Sibling domain capabilities integrate through versioned public contracts, not direct access to internals.
- Generated artifacts never become the canonical source unless an accepted decision explicitly changes ownership.
- Provider and platform adapters depend on application ports; core behavior does not depend on a provider implementation.
- Read, plan, apply, verify, publish, and recover remain separate authority boundaries when consequential.
- Cross-repository references use releases, immutable commits, schemas, packages, or documented APIs rather than mutable default-branch assumptions.

## Ecosystem interfaces

- Empathy baseline
- Egolint
- Realm image publishing
- Hygiene policy
- Pace synchronization
- Observatory Repository Intelligence read models
- Holon Repository Intelligence component contracts

## Deployment and portability

The architecture favors independently usable local and self-hosted operation. Optional managed services may add availability, collaboration, support, and hosted infrastructure without becoming the canonical holder of portable state.

## Evidence and uncertainty

- **Observed:** Relay contains complete machine-readable action and workflow
  catalogs, independently consumable composite actions and reusable workflows,
  immutable-pin adoption examples, security validation gates, and an
  Aether-declared manual semantic-release workflow with verified recovery.
  Akashic #185 and Empathy #94 record completed hardened Repository Intelligence
  consumer proofs; #106 retains current publication reconciliation. Other
  consumer upgrades remain separately scoped. These are recorded acceptance
  claims reread on 2026-09-25, not newly executed deployment checks.
- **Decided for this draft:** The repository owns the bounded concern described here and participates through versioned contracts.
- **Proposed:** Target systems and later roadmap phases remain proposals until accepted and implemented.
- **Open question:** Which additional reusable producers should join the repository-wide release unit after v1?
