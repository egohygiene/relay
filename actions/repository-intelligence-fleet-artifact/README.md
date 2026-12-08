# Repository Intelligence Fleet Artifact

Experimental ordinary artifact transport for explicitly selected public
repository snapshots. Production callers select a reviewed full Relay commit;
`egohygiene/relay/actions/repository-intelligence-fleet-artifact@v1` is a discovery
alias, not evidence of runtime, producer or publication qualification.

The action admits Hygiene's exact public catalog selection before inspecting
artifact metadata. It runs the existing pinned Observatory fleet assembler,
isolates unavailable/stale inputs and uploads only its bounded `fleet.json` and
`fleet-artifact.json` handoff. A private/internal caller is denied. Repository
code is never executed; Pages and deployment remain consumer-owned.

## Inputs and outputs

Required inputs are `plan` and explicit UTC `as-of`. The plan selects exact
repository/source/run/attempt/artifact/ZIP identities; it performs no latest-run
search or implicit baseline lookup. Optional `catalog-root` and `runtime` select
trusted prepared sources outside the consumer checkout. `github-token` needs
read-only public Actions-artifact access. Current/recovery age and ordinary
retention inputs stay bounded by the existing source contracts.

Outputs expose assembly `status`, exact fleet/manifest paths and byte hashes,
the evaluation clock, and actual ordinary upload ID/digest when that stage runs.
Assembly readiness does not establish upload, deployment or adoption success.

See [the complete transport contract](../../docs/public-fleet-artifact-delivery.md)
and [source replay qualification](../../docs/public-fleet-assembler.md). Actual
current canary publications do not supply the required standalone Compare pair;
the qualified local site preview uses the exact native fleet without a hosted
manifest. No producer identity is synthesized or borrowed from another run.

## Permissions and evidence

Use `contents: read` and `actions: read`; do not grant Pages/content write or
inherit secrets for this collector. The action uploads an ordinary immutable
artifact only. Preserve each original capture time/represented commit and
separately select a genuine producer artifact for the host's intake. Failed
refresh may use only an explicit compatible retained baseline, preserving its
stale source state.

Actual provider acquisition/upload, host publication and live refresh/recovery
qualification remain separate gates. The native source controls and synthetic
transport admission tests do not claim those stages ran.
