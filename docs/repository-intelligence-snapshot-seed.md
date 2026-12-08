# One retained public snapshot seed

Refs [Relay #152](https://github.com/egohygiene/relay/issues/152) and
[#153](https://github.com/egohygiene/relay/issues/153).

The already registered `repository-intelligence.yml` artifact workflow now has
an explicit `artifact-mode`. `site` remains the default. The opt-in
`snapshot-seed` and `fleet` modes are bounded public Relay dogfood carriers;
they create ordinary artifacts and have no publisher or deployment stage.
Other consumers keep their existing direct builder/Compare action integration.

## Seed execution

After reviewing the exact source branch and action pins, select the registered
workflow with `artifact-mode: snapshot-seed`. The existing retention-days input
remains bounded from1 through90. The trusted policy job has no token permissions
and rejects unknown modes, private/non-Relay callers and untrusted events before
checkout or source lookup. It captures one UTC clock inside the actual attempt.

The seed job has only `contents: read` and `actions: read`. It checks out the
actual `github.sha` with full history and no persisted credentials, then calls
the immutable existing builder and Compare Artifact action at
`db2469f10fc4bf75dd7ff9dbb73467d8322a94dd`. A fresh bounded eight-commit Git Journey
projection and normalized snapshot use that same actual run clock. No raw
provider capture, HTML, summary or review envelope is relabeled a snapshot.

The Compare action selects `expected-baseline: none` under the existing
`legacy-adr` normalization profile. Its ordinary artifact contains exactly:

- `projection.json`: the actual original normalized projection input.
- `snapshot.json`: the matching native alpha.2 snapshot.
- `snapshot-bundle.json`: the existing closed immutable transport manifest.

The manifest binds the real repository/source/run/attempt/event, original
observation, exact runtime lock and canonical file hashes. The real upload ID
and ZIP digest are separate from those canonical hashes. An independent ordinary
receipt records the actual upload outcome. The final job gate requires both
uploads' real IDs/digests; an absent upload cannot yield a successful seed job.

Comparison remains unavailable because this first seed has no prior snapshot.
It is sufficient for the first truthful partial fleet. Two compatible captures,
live Compare, upgrade and recovery remain later #152 acceptance.

## Fleet execution

The separate `fleet` job requires an explicit public Relay manual attempt and
the existing data-only fleet action. `fleet-request-json` is one closed
invocation envelope with exact string fields `plan_json`, `plan_sha256` and
`as_of`. It uses the caller's existing read-only token through the action's
default; no additional secret or cross-repository credential is introduced.
The wrapper prevents exceeding GitHub's25-input dispatch limit while preserving
the action's original file-plan interface.

Select only the successful seed attempt's actual source SHA, artifact ID, ZIP
digest and original native boundary in the fleet plan. There is no latest/name
lookup, invented provider ID or mutable cloud pointer. Same-repository Actions
reads avoid depending on cross-repository token access. Failed/stale/missing
repository inputs retain their existing isolated states. The final job requires
the real ordinary fleet upload and canonical fleet/manifest digest bindings.

The checked fleet action pin is
`71d3e4b2ec637751e71255618fbf9026b44e6cd8`. Its source must be available and reviewed
before dispatch. A successful candidate-branch seed/fleet is genuine provider
evidence; it is not a canonical-main website producer. The website selector's
existing default-branch requirement remains unchanged.

## Compatibility and checks

The default `generate` job's prior steps, input definitions, global permissions,
concurrency and site/report upload semantics remain unchanged. Its only new
condition selects the default site mode; new mode jobs are separate. Malformed
mode requests fail instead of producing an all-skipped green run. The workflow
catalog records maximum conditional read authority; default site callers still
use their existing `contents: read` contract. No write scope, Pages artifact,
OIDC, protected environment, secret inheritance or consumer-code execution is
introduced into the new data jobs.

Focused tests execute the trusted policy and upload gates, preserve the parsed
default job/input contract, enforce exact per-mode permissions and keep existing
failure-observation tests. Native existing artifact admission remains the owner
for snapshot/fleet semantics. Actual hosted run/artifact proof is recorded only
after it occurs; local control metadata is never provider evidence.

## First actual candidate attempt

Actual manual [run 47986156604/1](https://github.com/egohygiene/relay/actions/runs/47986156604)
at source `c2647d77036c441213577a04198d9a277568bad6` passed the no-authority
policy and source checkout, then failed the builder's existing output-path
contract before normalization. Its configured output omitted the required
`intelligence` subtree suffix. Compare/retention and the fleet job did not run;
that failed attempt supplies no successful seed evidence.

The corrected source selects
`.cache/repository-intelligence-seed-site/intelligence`. A regression now calls
the real builder path validator on the workflow's configured directories and
proves the failed prior value is rejected. The original guard and failed
attempt remain unchanged. A later successful run must supply its own actual
source, clocks and ordinary artifact IDs; it cannot reuse this failure as proof.

Decision impact: reference existing Relay ADR0007/0010 and the existing
snapshot retention/Compare artifact contracts. ADR not required: this connects
their already defined ordinary-artifact behavior to an existing read-only
workflow without changing data ownership, approval or publication authority.
