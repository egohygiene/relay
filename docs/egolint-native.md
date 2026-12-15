# Shared EgoLint native trial

This is the first source-pinned checkpoint of
[Relay #49](https://github.com/egohygiene/relay/issues/49). It runs EgoLint's existing native CLI
through its own Action. It does not require Docker or an unpublished full-engine image. The signed
release/image workflow and actual hosted consumer acceptance remain later checkpoints of the same
issue.

## Thin manual caller

Pin this reusable workflow to the full reviewed Relay commit containing it:

```yaml
name: EgoLint native trial
on:
  workflow_dispatch:
permissions:
  contents: read
jobs:
  lint:
    uses: egohygiene/relay/.github/workflows/egolint-native.yml@REPLACE_WITH_REVIEWED_RELAY_SHA
    with:
      profile: fast
      enforcement: observe
      retain-reports: false
```

Merge the caller onto its default branch to expose the Run workflow button. This example enables no
automatic run, changes no existing lint tools, and passes no secrets. Do not use a mutable branch or
version alias for this trial. The workflow's source pin is the reviewable alpha producer
`5c0f8e8914c8ce1ee0cf37e66fdf9d2f85ee4d77`, not a claimed signed release.

`config` optionally selects an existing consumer-relative EgoLint TOML file; empty uses the CLI's
normal discovery. An explicit `enforcement` input defaults to `observe` and overrides configured
mode. Keep ratchet's reviewed repository/baseline/checksum in consumer configuration and pass its
explicit `evaluation-date`. EgoLint owns mode, applicability, report, finding and baseline
semantics; Relay does not implement alternative thresholds or convert findings into success itself.

## Execution and evidence

The workflow separates the complete consumer checkout at `github.sha` from the immutable producer
checkout. Only producer code is executed. Both checkouts disable persisted credentials. The isolated
Action forwards only recognized caller event provenance alongside its minimal runtime environment. A
PR caller evaluates GitHub's represented merge commit, rather than silently relabelling the PR head
as that merge. Unsupported events, including `pull_request_target`, are refused before checkout.

Native `fast` policy checks inspect the whole consumer. This is not MegaLinter's changed-source
engine scan. Broader `holistic` and `dependency-debt` profiles explicitly prepare EgoLint's pinned
Cargo Machete provider before execution; security/native applicability remains EgoLint-owned.
Missing prerequisites and incomplete execution remain errors, including in observe mode. Profile
selection is not proof that all engine-backed tools ran.

The Action preserves effective exit codes: 0 for a passed adoption result, 1 for blocking findings,
2 for configuration/invocation failure, 3 for incomplete execution, and 4 for
filesystem/serialization/internal failure. Observe can return 0 while retaining findings. Manual
mode executes on dispatch and skips automatic events through the CLI's own explicit skipped-run
result. Ratchet and enforce retain the same behavior as local EgoLint. The workflow's final step
reasserts that exact result after optional retention; missing process results and failed requested
uploads cannot become green.

Canonical report retention is **off by default**. Selecting `retain-reports` uploads only
`.reports/egolint/run.json` and `.reports/egolint/egolint.sarif` for the selected 1–90 days (default
3), available to repository readers. Configuration/internal-failure fallback is not uploaded. No raw
MegaLinter JSON, raw SARIF, source tree, process logs or broad report directory is uploaded. Review
canonical diagnostics for the repository's visibility before opting in. No Security-tab upload,
Pages deployment, registry push, report publication or cache is requested.

`egolint-exit-code` is empty if the Action could not produce a supported result.
`report-artifact-name` is empty unless upload succeeded. Cancelling a superseded read-only run does
not establish a completed check or retained evidence. Workflow time is bounded to 20 minutes; the
consumer owns when it invokes this workflow and its applicable runner allowance/billing.

## Sprint 1 source qualification — December 15, 2026

The [final local rehearsal](evidence/egolint-native-sprint1-final-2026-12-15.json) repeats all eight
CLI/Action pairs against final producer `5c0f8e8914c8ce1ee0cf37e66fdf9d2f85ee4d77`, including the
preflight diagnostic redaction fix. All pairs preserve source, modes and index bytes, with no engine
invocation or command doubles. Final preflight controls omit invalid choice values before
build/output creation; the predecessor reflection control is retained as a distinct initial-source
result. The earlier receipt below keeps its original producer, binary and clock. Neither replay is a
hosted result.

The [initial local rehearsal](evidence/egolint-native-sprint1-2026-12-15.json) binds producer
`ea893fc1e87d0c507d4319a7ffa6b35ec919aa10` and the actual Rust1.85.1 release executable. Real Cargo
and the Action entrypoint run against isolated public EgoLint/Mantle source plus two explicitly
synthetic consumers; eight observe/enforce pairs match direct local CLI findings, represented
source, mode and exit code. The Action retains workflow_dispatch while the local CLI retains local
invocation. Source bytes, modes and index bytes stay unchanged. Mantle b56a4328 retains223 findings:
observe0, enforce1. Prepared trusted registry caches are reused offline; no build or command is
doubled. This does not qualify cold network acquisition, official downloads, hosted scheduling or
artifact upload.

The controller now preserves EgoLint's documented internal exit4. Its fallback output is excluded
from retention, matching the existing configuration-error boundary. Seven focused workflow tests
exercise actual Bash preflight and result logic, including malformed status/retention refusal.
Actionlint and the26-entry lifecycle contract pass. The full926-test baseline and candidate retain
exactly the same16failures,25errors,101skips and41 failure/error case records; all seven catalog
diagnostics are identical. Those existing metadata/Intelligence gaps remain separate from this
native source checkpoint. No hosted workflow or required hosted scheduling fixture was dispatched;
that acceptance remains open.

## Remaining integration work

The [local qualification receipt](evidence/egolint-native-trial-2026-12-09.json) records actual
Action-entrypoint execution with real Cargo and the compiled native CLI on exact EgoLint and Mantle
source worktrees. Prepared registry/build caches were reused; this is not a clean
network-acquisition qualification. EgoLint returned no findings. Mantle retained the same 222
findings in observe (exit 0) and enforce (exit 1), with source and index bytes unchanged. The seven
focused workflow tests execute the actual Bash preflight/result gates; actionlint and five lifecycle
controls pass.

The full Relay suite is not green: this candidate runs 883 tests and retains 16 failures, 25 errors
and 93 skips. A separate unchanged-main replay runs 876 tests with the same 41 failure/error case
records and the same skips. The catalog validator separately retains its same eight baseline
diagnostics. These broader Intelligence/catalog test gaps remain explicit; they are not evidence
that the new workflow has hosted acceptance.

Source/controller tests and actual local Action canaries are separate from a hosted
reusable-workflow run. The engine, fix-preview, released distribution, changed-source scheduling,
and two genuine hosted consumer proofs remain under #49 and EgoLint #5. Existing direct MegaLinter
checks remain selected until the consumer accepts an adoption baseline.

Repository Intelligence Health collection is owned by #150; declared-dependency architecture views
are owned by #148 and the existing graph/read-model contracts. A retained native report is not
automatically a normalized Health snapshot, an ontology update or a live publication. Connect those
through their existing versioned admission paths instead of parsing console text or creating a
second architecture registry.
