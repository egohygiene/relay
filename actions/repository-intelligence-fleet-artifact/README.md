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

Select exactly one file `plan` or inline `plan-json`; inline bytes require
`plan-sha256`, while the historical explicit file interface remains compatible
without that optional digest. Supply the explicit UTC `as-of` for either form.
The plan selects exact repository/source/run/attempt/artifact/ZIP identities;
it performs no latest-run search or implicit baseline lookup. Optional `catalog-root` and `runtime` select
trusted prepared sources outside the consumer checkout. `github-token` needs
read-only public Actions-artifact access. Current/recovery age and ordinary
retention inputs stay bounded by the existing source contracts.

Outputs expose assembly `status`, exact fleet/manifest paths and byte hashes,
the evaluation clock, and actual ordinary upload ID/digest when that stage runs.
Assembly readiness does not establish upload, deployment or adoption success.

For manual workflows with a bounded number of input fields, `request-json`
accepts a single closed invocation envelope. It contains exactly the string
fields `plan_json`, `plan_sha256` and `as_of`, and conflicts with every individual
plan/clock input. `plan_json` is the original plan text, not a reserialized JSON
object; its checksum binds the original UTF-8 bytes. The envelope changes no
fleet model or public-admission semantics.

Before catalog/runtime/artifact acquisition, a stdlib-only binder denies
private/unknown callers, conflicting sources, wrong hashes, duplicate JSON
members, invalid clocks, unbounded files and symlink/FIFO inputs. It retains
the checked bytes in a private runner-temporary file outside the consumer
checkout. No consumer program runs. Only the private bound path and explicit
clock reach the next step; a digest of non-admitted input rows is not projected
into public action outputs. The existing collector still performs authoritative
public membership and complete artifact-plan validation before provider lookup.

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
