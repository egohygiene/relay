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

Global preparation failures keep exit code 3 and the existing refusal prefix.
The diagnostic adds only one fixed local `phase`: `invocation`,
`catalog-acquisition`, `runtime-acquisition`, `plan-admission`,
`output-initialization`, `artifact-acquisition`, `assembly` or `handoff-output`.
Unknown, missing and nonbuiltin phase values retain the exact generic fallback.
No exception text, class, request, URL, path, token or provider body is printed.
Per-repository acquisition failures remain isolated under their original states;
they are not converted into global failures. A runtime child retains its own
exit result and diagnostic; the parent invents no second phase for that result.

The [source review](../../docs/evidence/public-fleet-global-phases-2026-12-09.json)
keeps the actual earlier generic failure unresolved. Its offline native golden
preserves fleet, source plan and review bytes; only the manifest's existing
`generator.implementation_sha256` changes to match the executed helper bytes.
The existing workflow selects reviewed functional source
`7a6cddb327aed41b8e05c7769e31753cf9370608`; a later carrier merge has its own
source identity. This diagnostic adds no requests, retries, gates or deployer.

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
and [source replay qualification](../../docs/public-fleet-assembler.md). The
original consumer canary publications did not retain the standalone normalized
pair. A separate actual Relay seed and ordinary fleet now have
[provider/native proof](../../docs/evidence/public-fleet-provider-2026-12-08.json).
The earlier local site preview without a hosted manifest remains its own dated
source proof. No producer identity is synthesized or borrowed from another run.

## Permissions and evidence

Use `contents: read` and `actions: read`; do not grant Pages/content write or
inherit secrets for this collector. The action uploads an ordinary immutable
artifact only. Preserve each original capture time/represented commit and
separately select a genuine producer artifact for the host's intake. Failed
refresh may use only an explicit compatible retained baseline, preserving its
stale source state.

Provider acquisition/upload, host publication and live refresh/recovery have
separate evidence. Native source controls and synthetic transport admission
tests do not stand in for those stages.

The recorded ordinary fleet run `47989660833/1` retained artifact `16134774896`
from exact generator `71d3e4b2ec637751e71255618fbf9026b44e6cd8`. It contains one
genuine Relay observation plus an explicit unavailable Empathy selection. Native
replay reproduces every canonical fleet byte; controlled recovery/expiry cases
keep their negative-test status and original clocks. The source is a candidate
branch, so canonical-main website selection remains a separate integration gate.
