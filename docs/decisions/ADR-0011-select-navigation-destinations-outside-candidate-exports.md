---
schema: egohygiene.architecture-decision/v1
id: ADR-0011
title: Select navigation destinations independently from candidate exports
status: proposed
date: "2026-12-07"
decision_scope: repository
visibility: public
owners: [egohygiene/relay]
issue: https://github.com/egohygiene/relay/issues/101
pull_request: null
related: [ADR-0007, ADR-0010]
supersedes: []
superseded_by: []
affected_repositories: [egohygiene/relay, egohygiene/.github, egohygiene/egohygiene.io]
affected_contracts:
  - egohygiene.repository-dashboard-directory/v1
  - egohygiene.website.repository-publications/v1
  - egohygiene.relay.organization-intelligence-static-intake/v1
implementation_status: in_progress
evidence: []
exceptions: []
approval: null
extensions: {}
---

# ADR-0011: Select navigation destinations independently from candidate exports

## Context

The existing organization compositor already uses a reviewed repository
directory and an explicit repository-publications catalog. The static receiver
previously admitted GitHub and project Pages hyperlinks only, so genuine
canonical Akashic custom-host and entity links were denied. Trusting an export's
own anchors to enlarge that allowlist would let candidate content authorize its
own destinations. Source-declared navigation, HTTP availability and retained
publication evidence also have different meanings.

The existing Hygiene route registry owns canonical paths. Each consumer owns
its host and publication. Relay owns static compatibility and the repository
shell under ADR-0007; ADR-0010 separates deterministic bundle and provider facts.

## Decision

Propose two optional, independently selected inputs to the existing receiver:
the existing repository directory for exact root destinations, and the existing
repository-publications catalog for its explicitly listed child routes. A trusted
controller selects each immutable source revision/path and SHA-256 separately
from the candidate export at both review and publication preparation seams.
A separately selected navigation assessment clock may admit newer owner source
observations without rewriting older model/publication clocks. Its omission
retains the existing model clock; a future assessment is denied.

Relay projects only admissible public identities before inspecting row URLs or
provenance. It derives child paths from the immutable Hygiene repository route
profile and permits only the existing bounded query vocabulary. No host-wide
allowlist or replacement navigation registry is introduced. A directory root
does not establish child-route adoption; a source declaration does not establish
publication or current availability.

An explicit organization-dashboard URL may be selected by a public repository
consumer. Its deterministic return link carries the canonical repository and
view; browser enhancement preserves bounded shared query/entity context. It
does not discover a host or permit private/internal consumers to expose their
identity through a public organization link.

This proposal records the new trust input boundary. It does not accept itself,
change upstream meaning, or grant deployment authority.

## Alternatives considered and rejected

- Permit arbitrary HTTPS hosts: rejected because the candidate could choose an
  unrelated destination and hide a faulty source binding.
- Extract allowlisted hosts from candidate HTML: rejected because it is self
  authorization, not independent controller selection.
- Substitute project Pages aliases for canonical custom domains: rejected
  because redirect aliases are not the consumer's canonical identity.
- Build another navigation registry: rejected because the directory,
  publications catalog and Hygiene route profile already own the inputs.

## Consequences and tradeoffs

Empty inputs retain previous receiver behavior. New callers must retain the
selected source references and hashes in their existing controller selection;
the unchanged intake receipt alone does not prove input transport authenticity.
Raw policy hashes or excluded-row counts do not enter public receipts, so hidden
row changes cannot alter the public projection. Inaccessible or unready
repositories retain their owner-defined UI state.

The optional return decorator composes with Identity gallery bytes through one
deterministic transformation. Native validation still compares the exact result
and refuses changed assets or unrelated gallery content. The existing no-input
renderer and consumer-owned publication boundary remain compatible.

## Implementation and evidence links

- [Receiver](../../actions/repository-intelligence-static-intake/scripts/static_intake.py)
- [Public return decorator](../../actions/repository-intelligence/scripts/apply_repository_navigation.py)
- [Native URL/privacy controls](../../tests/test_static_intake_navigation.py)
- [Repository composition controls](../../tests/test_repository_intelligence_navigation.py)
- [Navigation guide](../repository-intelligence-connected-navigation.md)

Local source tests are implementation evidence, not human acceptance or hosted
publication proof. Provider, live deployment and recovery remain separate.

## Replacement or exit strategy

Omit the optional inputs and org-return setting to retain the original static
boundary. Previously selected immutable sources and bundles remain available.
If an upstream owner supplies a richer compatible navigation contract, adopt a
new exact pin and compatibility tests rather than silently expanding this
projection's interpretation.

## Follow-up work

Relay #101 owns route integration and acceptance. Website #27 and organization
#41 own actual export/controller adoption and publication. This change leaves
all broader parent acceptance and human decision disposition separate.
