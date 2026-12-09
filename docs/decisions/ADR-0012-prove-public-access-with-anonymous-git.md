---
schema: egohygiene.architecture-decision/v1
id: ADR-0012
title: Prove public repository access with anonymous Git and exact REST metadata
status: proposed
date: "2026-12-09"
decision_scope: repository
visibility: public
owners: [egohygiene/relay]
issue: https://github.com/egohygiene/relay/issues/207
pull_request: https://github.com/egohygiene/relay/pull/208
related: [ADR-0002, ADR-0007, ADR-0010]
supersedes: []
superseded_by: []
affected_repositories: [egohygiene/relay, egohygiene/identity]
affected_contracts:
  - egohygiene.relay.github-source-capture-receipt/v1
  - egohygiene.relay.source-capture-plan/v1
implementation_status: in_progress
evidence:
  - type: implementation
    url: https://github.com/egohygiene/relay/blob/2caa05bf93485f5b48a99d1c6f744df96b2f2dc0/actions/repository-intelligence-github-sources/scripts/capture_github_sources.py
    description: Reachable functional source implements anonymous negotiated Git reads and exact public metadata fences within the existing budgets.
  - type: implementation
    url: https://github.com/egohygiene/relay/blob/2caa05bf93485f5b48a99d1c6f744df96b2f2dc0/tests/test_repository_github_public_proof.py
    description: Focused protocol, privacy, budget, visibility/source and synthetic base-output controls; source tests are distinct from hosted adoption.
  - type: pull_request
    url: https://github.com/egohygiene/relay/pull/208
    description: Draft source review; a merge or successful experiment does not accept this decision.
exceptions: []
approval: null
extensions: {}
---

# ADR-0012: Prove public repository access with anonymous Git and exact REST metadata

## Context

Public capture must establish unauthenticated repository access before reading
inventories and again before producing a handoff. Anonymous REST quota exhaustion
can deny that access check while the authorized inventory quota remains healthy.
Relay #207 records the current diagnosis; earlier generic failures retain their
unknown historical subcauses. Authorized metadata alone cannot prove anonymous
access or permit private capture. ADR-0002/0007/0010 preserve least privilege,
public-safe sibling semantics and consumer-owned publication.

## Decision

Propose anonymous Git smart HTTP v2 negotiation followed by an actual read-only
`ls-refs HEAD` result at the fixed declared GitHub repository. Then require exact
REST metadata with `private: false`, `visibility: public`, full name and numeric
repository ID. The optional token applies only to eligible fixed-origin REST
reads; an omitted token leaves REST anonymous. Repeat both requirements before
output. Capabilities alone, zero/missing HEAD, redirects or unknown visibility
deny admission. HEAD never replaces or constrains the represented source commit.

Send no authorization or cookie headers to Git, execute no credential helpers
or consumer code, keep HTTPS verification and retain no raw refs/object IDs.
Count all requests and response bodies in the existing 128-request, 2-MiB API,
32-MiB total and 240-second budgets. Git bodies have an additional combined
16-KiB bound per proof. Reserve three requests, 45 seconds and 2 MiB plus 16 KiB
for the final fence. No automatic retries or quota-avoidance data collector is
added: Git only proves public read access through its official read service.

Keep release/ref/asset pagination anonymous and public-only, including truthful
unavailable/partial states when its REST quota is exhausted. Preserve schemas,
normalized meaning, actor/body omissions, source clocks and publication owners.
This proposed record grants no authority or human acceptance.

## Alternatives considered and rejected

- Authenticated metadata alone could expose a repository accessible only to the
  token; it cannot replace actual anonymous access proof.
- Capabilities-only negotiation does not demonstrate a successful repository
  read. A real HEAD result is mandatory.
- Treating an exhausted check as public, disabling checks, following redirects
  or retrying through alternate credentials weakens admission and is rejected.
- Authenticating public-only release pagination changes which draft-visible
  inventory is paged; that separate scope remains unchanged.
- Raising quotas, timeouts or global limits conceals the existing bounds and
  is not part of this repair.

## Consequences and tradeoffs

This adds four Git requests across the two fences and a dependency on the
official read service. Its outage still denies capture. Stronger reserved
capacity can reduce inventory coverage inside the same limits; existing partial
states remain authoritative. The unchanged receipt value
`unauthenticated-before-and-after` describes the actual Git reads, with the
separate metadata requirement explicitly documented. The script's existing
self-checksum changes with its source; receipt fields do not change.

## Implementation and evidence links

- [Capture action and limits](../../actions/repository-intelligence-github-sources/README.md)
- [Dated source and probe checkpoint](../evidence/github-public-proof-2026-12-09.json)
- [Official Git protocol v2](https://git-scm.com/docs/gitprotocol-v2)

Forty local controls include malformed/private/auth/visibility-flip/budget cases
and a synthetic golden replay against the previous immutable source. One actual
anonymous negotiated Git probe used two requests and 245 response bytes and
stopped before REST metadata. Neither supplies a hosted producer, eligible seed,
publication, restore or decision acceptance.

## Replacement or exit strategy

Consumers may select the preceding reviewed immutable Relay revision, retaining
its strict anonymous REST admission and known quota limitation. A later provider
transport change requires another reviewed source/pin and compatibility proof;
no fallback may admit unknown/private evidence or silently expand collection.

## Follow-up work

Root reviews the complete source, adopts its exact resulting immutable owner in
Identity's existing publisher and qualifies an actual whole-success capture and
retained snapshot. Relay #146/#152/#153 retain their separate capture, genuine
Compare and fleet gates. Any human disposition of this proposal is separate.
