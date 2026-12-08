---
schema: aether.architecture-document/v1
id: relay-decisions
title: Relay Decisions
kind: architecture-document
version: 0.2.0
status: provisional
owners:
  - egohygiene
created: 2026-08-19
updated: 2026-09-22
governed_by:
  - architecture-decisions
depends_on:
  - relay-principles
  - relay-epistemology
  - relay-foundations
  - relay-system
  - relay-architecture
related:
  - relay-purpose
  - relay-vision
  - relay-pillars
  - relay-manifesto
supersedes: []
---

# Relay Decisions

## Purpose

This document preserves significant accepted architectural choices and their rationale. Issues coordinate work, proposals explore alternatives, and this file records decisions that constrain future implementation.

## Governance

Do not rewrite historical context to fit current understanding. Amend a record for corrections that do not change meaning; supersede it with a new record when the decision changes materially.

## Index

New proposals and the preserved historical index are listed in
[docs/decisions](docs/decisions/README.md). ADR-0011 is proposed; the historical
records below keep their recorded disposition.

- ADR-0001: Package reusable behavior outside templates
- ADR-0002: Default to least-privilege permissions
- ADR-0003: Require immutable references in consumer workflows
- ADR-0004: Preserve extracted Intelligence contract identities
- ADR-0005: Release the action catalog as one repository unit
- ADR-0006: Catalog workflow authority and failure semantics
- ADR-0007: Compose Repository Intelligence from bounded sibling contracts
- ADR-0008: Separate continuity orchestration from semantic authority
- ADR-0009: Separate product release identity from artifact validation profile
- ADR-0010: Separate deterministic Repository Intelligence builds from deployment receipts

## ADR-0001: Package reusable behavior outside templates

- **Status:** Accepted as the current architectural direction
- **Date:** 2026-08-19
- **Context:** Repository evidence and ecosystem ownership require an explicit durable boundary.
- **Decision:** Package reusable behavior outside templates.
- **Consequences:** The choice improves ownership and predictability while requiring maintained contracts, validation, and migration discipline.
- **Reconsider when:** New evidence shows that the boundary prevents standalone usefulness, safety, portability, or maintainability.

## ADR-0002: Default to least-privilege permissions

- **Status:** Accepted as the current architectural direction
- **Date:** 2026-08-19
- **Context:** Repository evidence and ecosystem ownership require an explicit durable boundary.
- **Decision:** Default to least-privilege permissions.
- **Consequences:** The choice improves ownership and predictability while requiring maintained contracts, validation, and migration discipline.
- **Reconsider when:** New evidence shows that the boundary prevents standalone usefulness, safety, portability, or maintainability.

## ADR-0003: Require immutable references in consumer workflows

- **Status:** Accepted as the current architectural direction
- **Date:** 2026-08-19
- **Context:** Repository evidence and ecosystem ownership require an explicit durable boundary.
- **Decision:** Require immutable references in consumer workflows.
- **Consequences:** The choice improves ownership and predictability while requiring maintained contracts, validation, and migration discipline.
- **Reconsider when:** New evidence shows that the boundary prevents standalone usefulness, safety, portability, or maintainability.

## ADR-0004: Preserve extracted Intelligence contract identities

- **Status:** Accepted for Intelligence v1
- **Date:** 2026-08-19
- **Context:** Empathy already emitted four named public contracts before their implementation moved into Relay. Their JSON Schema `$id` values use two historical namespaces: `egohygiene.github.io/contracts` for repository analytics and tree data, and `egohygiene.dev/schemas` for normalized reports and the dashboard aggregate.
- **Decision:** Preserve those `$id` values and schema names byte-compatibly for v1. Implementation ownership moving to Relay does not rename the data contract. New Relay-only contracts use the `egohygiene.github.io/relay/contracts` namespace.
- **Consequences:** Existing snapshots and consumers remain compatible. The historical namespace split is explicit rather than accidental. A future unified namespace requires a versioned v2 contract and documented compatibility aliases.
- **Reconsider when:** The organization can publish permanent redirects and a deliberate v2 migration plan.

## ADR-0005: Release the action catalog as one repository unit

- **Status:** Accepted for Relay v1
- **Date:** 2026-08-19
- **Context:** GitHub resolves a subdirectory action from a repository ref, so independent folder tags do not provide independent version graphs inside one repository.
- **Decision:** Validate and release every cataloged action at one immutable repository SemVer tag. Maintain an optional moving major alias for convenience while recommending full commit SHAs to consumers.
- **Consequences:** One release proves compatibility across actions and reusable workflows. A change to any public package advances the Relay repository version.
- **Reconsider when:** An action needs an incompatible cadence or trust boundary substantial enough to justify a separate repository.

## ADR-0006: Catalog workflow authority and failure semantics

- **Status:** Accepted for Relay v1
- **Date:** 2026-08-21
- **Context:** Workflow YAML exposes executable behavior but does not provide one stable inventory for ownership, caller parameters, permission ceilings, runtime bounds, concurrency, or failure behavior. Security review and future Pace reconciliation need that contract without inferring intent from implementation text.
- **Decision:** Maintain `workflow-catalog.json` as the complete inventory of current internal and reusable workflows. Require explicit owner, purpose, audience, permissions, timeout, concurrency, inputs, outputs, and failure semantics. Reject uncataloged workflows, mutable remote dependencies, `write-all`, `pull_request_target`, and runnable jobs without timeouts.
- **Consequences:** Reviewers and automation can compare declared authority with implementation. Adding a workflow becomes an explicit contract change. The catalog duplicates a bounded amount of YAML metadata and therefore requires executable drift checks.
- **Reconsider when:** GitHub provides a portable native workflow manifest with equivalent closed, versioned semantics that Pace and offline validators can consume.

## ADR-0007: Compose Repository Intelligence from bounded sibling contracts

- **Status:** Accepted for the Repository Intelligence experience
- **Date:** 2026-08-25
- **Context:** The operational site needs normalized cross-provider truth, reusable visual primitives, deterministic route composition, and consumer-owned publication. Combining those concerns in one repository would duplicate authority and make generated browser state look canonical.
- **Decision:** Observatory owns the versioned public-safe read model, Holon owns framework-neutral visual primitives, and Relay owns the static route shell, action/workflow execution, bundle validation, and publication artifact. Relay accepts only a repository- and commit-matched snapshot, renders missing evidence explicitly, keeps browser resume state local-only, and retains one consumer-owned deployment boundary.
- **Consequences:** `/now/` can answer operational questions without scraping providers or manufacturing readiness. Sibling changes require pinned contract evidence and compatibility tests. The routed shell may reserve future pages before their focused projections exist, but those pages must state that limitation honestly.
- **Reconsider when:** A versioned shared site runtime can preserve the same offline determinism, privacy boundary, and consumer-owned publication with less duplicated composition code.

## ADR-0008: Separate continuity orchestration from semantic authority

- **Status:** Accepted for the proposed continuity preflight contract
- **Date:** 2026-09-09
- **Context:** Agents need one local pre-PR check and one CI backstop, but Relay cannot safely infer repository state, duplicate upstream policy, or centralize private handoff prose.
- **Decision:** Pin Aether, Hygiene, EgoLint, and Holon contracts immutably; require explicit base/head and live-evidence inputs; expose one privacy-safe result across local and CI execution; prohibit semantic authoring and repository/provider writes. Keep unreleased inputs at `observe`.
- **Consequences:** Consumers receive consistent evidence and exact corrective actions while retaining semantic ownership. Release promotion requires coordinated sibling releases and reviewed repinning. CI can detect but cannot repair a stale checkpoint.
- **Reconsider when:** A released owner contract supplies an equivalent portable orchestration envelope without transferring semantic or write authority to Relay.

## ADR-0009: Separate product release identity from artifact validation profile

- **Status:** Accepted for Relay v1 publication
- **Date:** 2026-09-12
- **Context:** Relay's profile identifiers name artifact classes and their validation and rollback contracts. Reusing a generic profile such as `binary` as the outer archive and GitHub Release name exposes an internal policy category as if it were the consumer product identity.
- **Decision:** Keep the profile authoritative for evidence validation and accept a separately bounded optional product-facing release name. Use that name consistently for the outer archive, annotated-tag message, Release title, notes, and identical-release resume lookup; retain the profile as the default for compatibility.
- **Consequences:** Consumers can publish recognizable product assets without creating product-specific validation profiles. Both identifiers remain explicit, safe, and independently reviewable, and an existing immutable release cannot be resumed under a contradictory name.
- **Reconsider when:** A versioned repository release declaration supplies an equivalent product-identity field that Relay can consume without inferring or owning consumer semantics.

## ADR-0010: Separate deterministic Repository Intelligence builds from deployment receipts

- **Status:** Accepted for Repository Intelligence deployment provenance
- **Date:** 2026-09-22
- **Context:** A Relay artifact must identify exactly what was built while consumer deployment runs add environment, URL, run-attempt, composition, and rollback facts that would make the shared bundle deployment-specific.
- **Decision:** Put a versioned deterministic build manifest inside the Relay artifact and keep consumer composition verification and deployment receipts outside it. Relay validates the handoff but never deploys, selects a provider environment, or owns a consumer rollback.
- **Consequences:** One bundle digest can be reproduced across deployment attempts, and each consumer can retain auditable deployment provenance without transferring Pages authority or injecting deployment metadata into Relay output. Consumer workflows must preserve and publish their receipts separately from the site bundle.
- **Reconsider when:** A deployment provider supplies an equivalent portable, public-safe, immutable attestation that preserves the same consumer-authority and deterministic-bundle boundary.

## Open decisions

- Exact self-hosted, managed, and organization-integrated deployment boundaries.
- Which target systems must exist before the architecture status may become active.

## Evidence and uncertainty

- **Observed:** The repository README establishes the intended boundary as the reusable GitHub Actions, workflows, automation components, and CI orchestration library for the organization; significant implementation remains incomplete.
- **Decided for this draft:** The repository owns the bounded concern described here and participates through versioned contracts.
- **Proposed:** Target systems and later roadmap phases remain proposals until accepted and implemented.
- **Open question:** Which parts of this draft should become active in the first independently versioned release?

## Identifier format migration (2026-10-18)

The maintainer selected four-digit numbering in [Hygiene #73](https://github.com/egohygiene/hygiene/issues/73). This padding-only migration changes current labels and anchors; logical numbers, decision content, dates and disposition remain unchanged. Git retains prior versions. New canonical records use `ADR-NNNN` under Hygiene policy v1.2.0.

| Previous ID | Current ID | Record |
| --- | --- | --- |
| `ADR-001` | `ADR-0001` | [DECISIONS.md](DECISIONS.md#adr-0001-package-reusable-behavior-outside-templates) |
| `ADR-002` | `ADR-0002` | [DECISIONS.md](DECISIONS.md#adr-0002-default-to-least-privilege-permissions) |
| `ADR-003` | `ADR-0003` | [DECISIONS.md](DECISIONS.md#adr-0003-require-immutable-references-in-consumer-workflows) |
| `ADR-004` | `ADR-0004` | [DECISIONS.md](DECISIONS.md#adr-0004-preserve-extracted-intelligence-contract-identities) |
| `ADR-005` | `ADR-0005` | [DECISIONS.md](DECISIONS.md#adr-0005-release-the-action-catalog-as-one-repository-unit) |
| `ADR-006` | `ADR-0006` | [DECISIONS.md](DECISIONS.md#adr-0006-catalog-workflow-authority-and-failure-semantics) |
| `ADR-007` | `ADR-0007` | [DECISIONS.md](DECISIONS.md#adr-0007-compose-repository-intelligence-from-bounded-sibling-contracts) |
| `ADR-008` | `ADR-0008` | [DECISIONS.md](DECISIONS.md#adr-0008-separate-continuity-orchestration-from-semantic-authority) |
| `ADR-009` | `ADR-0009` | [DECISIONS.md](DECISIONS.md#adr-0009-separate-product-release-identity-from-artifact-validation-profile) |
| `ADR-010` | `ADR-0010` | [DECISIONS.md](DECISIONS.md#adr-0010-separate-deterministic-repository-intelligence-builds-from-deployment-receipts) |
