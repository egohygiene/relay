# Reusable workflows

The complete current and internal workflow inventory lives in
[`workflow-catalog.json`](../../workflow-catalog.json); its security and caller
contract is explained in [`WORKFLOW_CATALOG.md`](../../WORKFLOW_CATALOG.md).

Relay workflows are opinionated orchestration layers over the smaller actions
in [`actions/`](../../actions/). The repository-intelligence workflow checks
out complete caller history, invokes the action from the exact called Relay
revision through GitHub's `$/` syntax, builds the routed site, and uploads it as
an ordinary workflow artifact.

## Repository Intelligence artifact workflow

`repository-intelligence.yml` is an artifact-only, read-only workflow. A
consumer-owned wrapper may call it from a same-repository pull request, fork
pull request, configured-default-branch push, or manual dispatch. Both pull
request classes receive the same candidate-code ceiling: `contents: read`, no
secrets, no cache, no write or Pages permission, and no execution of consumer
build, test, package-manager, or installation commands. The workflow never uses
`pull_request_target` and never uploads or deploys a Pages artifact.

The caller's `github.sha` is the represented consumer revision. Relay-local
actions resolve through `$/` from the exact called Relay revision rather than
from the consumer checkout. For a manual consumer rebuild, the consumer owns a
`workflow_dispatch` wrapper and the selected ref supplies that revision;
directly dispatching Relay's workflow analyzes Relay itself.

Successful output is uploaded under
`repository-intelligence-site-v1-<repository-id>-<full-represented-sha>-<run-id>-<attempt>`.
The caller selects 1–90 days of site retention, with 30 days by default, and
receives `artifact-name` plus `artifact-digest`. Every run that reaches evidence
preservation also attempts a fixed, sanitized
`repository-intelligence-run-report.json`. Relay wraps it as
`relay-report-repository-intelligence-v1-<run-id>-<attempt>`, retains it for a
non-configurable 30 days, and returns `report-artifact-name`,
`report-artifact-digest`, and `report-manifest-sha256`.

An actionable failure preserves that report before the workflow reasserts the
failure. Partial site bytes are never uploaded as a successful artifact.
The called workflow group is
`relay-intelligence-v1-${{ github.repository }}-${{ github.workflow_ref }}-${{ github.ref }}`;
superseded runs cancel only for the same contract, repository, exact caller
workflow path/ref identity, and target ref. Consumer wrappers use a distinct
prefix to prevent caller/called self-cancellation. GitHub may cancel a runner
before report preservation, and an artifact-service outage can prevent
evidence upload. Neither limitation
transfers deployment authority to Relay. See the full
[publication and trust contract](../../docs/repository-intelligence-publication.md).

## Repository journals

`repository-journal.yml` is the default no-billing surface. It collects bounded
GitHub evidence or accepts caller-produced evidence, validates deterministic or
reviewed-manual candidate statements against exact evidence record IDs, renders
through the pinned Aether contract, and retains the complete result. It has no
Copilot permission and never checks out consumer code.

`repository-journal-copilot.yml` is a separate explicit opt-in with job-scoped
`copilot-requests: write`. Unknown policy, permission, billing, credential, or
runtime state prevents the single no-tool invocation and produces an honest
unavailable result. Relay's weekly/manual dogfood caller uses deterministic
mode, so the current capability works without account setup. See the
[contract and recovery guide](../../docs/repository-journal.md).

## Artifact size budgets

`artifact-budget.yml` downloads caller-produced current and optional baseline
artifacts, then normalizes filesystem bytes or consumer-produced Size Limit JSON
into a deterministic v1 report. It never checks out or executes consumer code,
uses only `contents: read`, and defaults to advisory evidence. Blocking mode
uploads the report before failing on exceeded budgets, missing baselines, or
unsupported measurements. See the [web and native examples](../../examples/workflows/artifact-budget.md).

The continuity preflight checks out the exact caller candidate without
credentials, acquires the pinned EgoLint source and checksum-locked Cargo
dependencies, then runs the shared adapter offline. It emits at most twenty
privacy-safe annotations and one retention-governed result artifact. Cancelled
or retried runs have no repository effects; missing history, unsupported
contracts, and unavailable validation remain explicit, while private output
stays allowlisted.

## Repository architecture validation

`repository-architecture-validation.yml` composes the local architecture/ADR
adapter and diagram inventory at an immutable Relay revision. It keeps caller
code untrusted, prepares the pinned runtime in isolated storage, retains exact
normalized current-run files through `preserve-ci-report`, and emits bounded
annotations and a stage summary before final enforcement. Semantic findings
are advisory; unavailable execution and failed reporting are failures. See the
[caller and evidence contract](../../docs/repository-architecture-workflow.md).
This workflow is experimental and is not yet a fleet rollout or live acceptance
claim.

## Default branch compatibility

`main` remains the preferred default branch for new Ego Hygiene repositories,
but Relay reusable workflows are compatible with consumers whose configured
default branch is `master`.

For normal GitHub-hosted reusable workflow and composite-action calls, omit the
`default-branch` input and allow Relay to use
`github.event.repository.default_branch`. The explicit input is for local,
synthetic, or otherwise metadata-limited contexts; Repository Intelligence uses
`main` only as its final conventional fallback when neither source is available.
A pull-request head, fork branch, release branch, or other current ref must not
be treated as evidence of the repository's default branch.

When GitHub requires a static conventional-primary-branch trigger, support both
names at the trigger boundary:

```yaml
on:
  push:
    branches:
      - main
      - master
```

That compatibility list is not a deployment authorization. Workflows that may
publish releases or deployments must still gate execution against the
repository's configured default branch, for example:

```yaml
if: "${{ github.ref_name == github.event.repository.default_branch }}"
```

If a workflow intentionally targets a different release or deployment branch,
configure that branch explicitly instead of adding `main` and `master`.
Repositories that still use `master` may migrate their actual default branch to
`main` as a separate governance change; Relay compatibility does not perform or
require that migration.

```yaml
jobs:
  intelligence:
    # egohygiene/relay repository-intelligence v1.1.0
    uses: egohygiene/relay/.github/workflows/repository-intelligence.yml@<full-commit-sha>
```

The successful site artifact contains exactly the validated generated subtree.
Its provenance classifies GitHub-public repositories as
`public-safe` and all other visibility states as `internal-only`. It never
deploys Pages and never uploads the private work directory. The caller may
override retention, output layout, or canonical input settings, but the
defaults require no configuration.

When an Observatory materialization is already present in the checkout, pass
its repository-relative path through `observatory-snapshot`. Relay requires the
read model to match both the caller repository and represented commit. Without
that input, `/now/` remains useful as a truthful shell and displays operational
state as unavailable rather than deriving it from unrelated metrics.

Use the composite action directly when the dashboard must be composed into an
existing Pages build. Workflow artifacts live in another job and cannot mutate
the caller's site directory:

```yaml
- name: Add repository intelligence to the site build
  # egohygiene/relay repository-intelligence v1.1.0
  uses: egohygiene/relay/actions/repository-intelligence@<full-commit-sha>
  with:
    output-directory: dist/intelligence
    observatory-snapshot: .cache/observatory/repository-intelligence.json
```

Production callers pin the full Relay commit SHA. The moving `v1` alias is a
discovery and controlled-update target, not an immutable consumer reference.
See the [complete pinned caller](../../examples/workflows/repository-intelligence.yml)
for an adoption-ready workflow.

## Semantic release

`release-prepare.yml` is the read-only entry point for Aether-declared release
planning and verification. It preserves success or failure evidence and has no
tag, release, registry, or deployment authority. `semantic-release.yml` is the
separate default-branch publication handoff: it reuses preparation in `verify`
mode, then passes the exact caller-built bundle to `release-artifact.yml`.

Consumer repositories own the manual-dispatch wrapper, artifact construction,
and every external registry or deployment adapter. Ordinary pull requests call
only the preparation workflow; they cannot reach the write-capable handoff.

## Publication review and Pages deployment

`publication-review.yml` accepts an ordinary artifact containing a complete,
caller-built static publication site. It never checks out the caller repository
or invokes a renderer. Under a static `actions: read` and `contents: read`
ceiling, it validates the `beacon.publication-hub/v1` catalog and complete
checksum inventory, then uploads the exact reviewed bytes under a unique
artifact name.

`publication-pages.yml` is a separate deployment-only surface. The request must
be a push or manual run on the caller's configured default branch. It invokes
the review workflow with read-only permissions, then a job with scoped
`pages: write` and `id-token: write` downloads only that reviewed artifact,
revalidates its tree digest, checks all remote-proof inputs before Pages receives
the bytes, deploys through `github-pages`, and verifies every file and route.

Both workflows use non-cancelling concurrency so a nested review cannot collide
with deployment and a newer run cannot interrupt a provider mutation.
Pull-request review and default-branch deployment use separate caller jobs with
static permissions; see the
[Antidote](../../examples/workflows/publication-pages-antidote.md) and
[Reflector](../../examples/workflows/publication-pages-reflector.md) examples.
Production consumers pin the full v1.3.0 Relay commit. Refs #38.

## Stale pull-request lifecycle

`stale-pull-requests.yml` is caller-scheduled and advisory by default. Exactly
one conditional plan job reads provider metadata, applies explicit exemptions,
and uploads one checksum-bound lifecycle plan. The default pull-request-only
path has no Issues permission; the issue-enabled path exists only when
`process-issues: true`. Neither path checks out or executes consumer code. The
matching apply job is separately gated by `advisory: false`, downloads that
exact plan, revalidates live state, and holds the only label, comment, and close
authority. Its Issues write permission is likewise absent from the default
pull-request-only path.

No item can close on its first eligible run. Relay first applies the configured
stale label and posts a visible warning with a versioned marker. A later run may
close only if the complete warning window has elapsed, the marker and label are
still present, closure is explicitly enabled, and provider activity has not
advanced. Activity and reopen events instead clear Relay lifecycle labels.
Issues remain outside the scan unless `process-issues: true` is explicitly set.

The consumer owns the schedule, label creation, permission ceiling, and mode.
The apply job also rejects any request not running from the configured default
branch.
Start with the [read-only caller](../../examples/workflows/stale-pull-requests.md),
review the bounded plan, and grant write authority only when warnings or closure
are intentionally enabled.

## Relay native adoption cohort

`intelligence-cohort.yml` is Relay's own manual public-main source/seed caller,
not a reusable publisher. It selects bounded public capture, native Journey,
Dependencies and Search at an immutable Relay source, then retains ordinary
snapshot/dashboard artifacts. Roadmap defaults false while its authored readiness
contradiction is under explicit review. It has no Pages/OIDC/write scope or
scheduled trigger; evidence-preserving concurrency keeps independent manual
receipts intact. See [the source handoff](../../docs/intelligence/native-adoption.md).
