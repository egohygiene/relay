# Source-bound native reports for Health

Refs [Relay150](https://github.com/egohygiene/relay/issues/150) and the existing [source composition](repository-source-composition.md).

The adapter at `actions/repository-intelligence/scripts/collect_native_health_report.py` consumes EgoLint's canonical report through a new explicit `egolint-native-health/v1` profile. It supplies the existing Health execution and findings facets. Adoption mode/effective exit, completeness and skipped execution stay independent. It does not label EgoLint as MegaLinter or infer healthy findings from an observe-mode zero exit.

The existing `health-collector.v1.lock.json`, OSV/MegaLinter/Scorecard summary interface and old unbound v1 rejection remain unchanged. This separate input must not be passed through legacy `PRODUCER=PATH`.

## Selected owners and trust boundary

`contracts/native-health-report.v1.lock.json` selects executable producer EgoLint `f26e5a17e0114792d342db2817b004b4d61d15e9`. Its canonical `schemas/report.schema.json` is byte-identical at inspected main `c1c77ad6090bae2e1a74baeebddeb1fce008daf6`: SHA256 `ea0c51d1622ff92c4eca6327a5e1fbd8cc31ec861462bff3f5b7a1073a387668`. The unchanged owner schema is retained at `contracts/native-health/egolint-report.schema.json`.

The caller independently qualifies the source Git commit/tree, producer invocation, original report bytes, effective policy digest and actual executable. The adapter compares the report against that selection. A report cannot fill in its own expected provenance, and current source values cannot be assigned to older unbound bytes. This is not signed producer attestation or hosted-artifact authentication.

`public_repository(repository)` authenticates exact membership through Relay's existing public-catalog adapter and separately locked Hygiene eaee94c public 30 capsule before the caller reads a report selection. No registry or old 28 default changes. Unknown/private identities are excluded before labels, report paths, hashes, counts or graph expansion. The report's paths, finding prose, configuration sources, ownership strings and invocation reason never enter the public projection.

## Interface

Call `admit_native_report(repository, source_commit, source_tree, observed_at, report_path, ...)` with the independently qualified `producer_revision`, `expected_report_sha256`, `expected_policy_sha256`, `expected_executable_sha256`, `capture_state` and `maximum_age_seconds`. The source builder owns the separate closed selection and its immutable Git-tree check; report path is a separate input.

For `observed`, all three expected SHA256 values are required. `missing`, `unavailable`, `failed`, `cancelled` and `skipped` require no report and null hashes; they produce no invented observed checks. A native manual-skip report remains a skipped execution with unknown findings. Dirty/mixed/unbound/invalid reports are rejected; production source plans must not promote a rejected result.

Source generation time comes from the original `generated_at_unix`. Expiry is derived under the caller's explicit age bound; stale evidence retains stale records and original clocks. A selected native producer always has partial Health inventory coverage, even when its report is fully normalized. Other collection domains are untouched, and Health's universal score remains null.

The closed result is described by `schemas/native-health-admission.v1.schema.json`. `validate_result(result, repository, commit, source_tree, observed_at)` reauthenticates public admission and recomputes the exact finite records/coverage from retained metadata. Both import and receipt validation use the standard library; only original report-schema admission lazily imports jsonschema. Portable receipt validation does not re-execute or authenticate a hosted producer. Original report SHA/executable/policy bindings remain retained provenance; raw report payload is not embedded.

## Actual qualification

[The bounded receipt](evidence/native-health-adapter-2026-12-10.json) records real Linux native execution on clean inspected-main sources, with immutable source/index preservation:

| Consumer | Native result | Health evidence |
| --- | --- | --- |
| EgoLint c1c77ad | Observe 0, clean, zero findings | Execution success; clear findings; selected inventory partial |
| Mantle 9b2eb5d | Observe 0 and enforce 1, identical 222 findings and effective policy | Same rendered findings posture; distinct adoption metadata and original clocks |

The actual producing debug binary is `665032db…`, built from the selected f26 source with Rust 1.85.1 using the existing cache. Two missing checksum-locked crates were fetched before the successful locked offline build. It is distinct from the older release binary 86896a31; reproducible native outputs do not assert identical compiler binaries.

Fourteen focused adapter controls and 25 existing Health renderer tests pass. Controls cover unbound/source/policy/executable mismatches, dirty/future/stale input, missing/failed/cancelled/skipped/partial execution, private poison inputs, ignored-prose invariance, exact cross-checkout captured-input equality and standard-library receipt tampering. Actual common ADR alpha.2 normalization and Health rendering pass for both consumers with original clocks and `score:null`.

Hosted collection/upload, source-builder and consumer workflow adoption, the matching Empathy regression, full fault matrix, broad CI, live publication, release and other platforms keep their own acceptance. No report bytes, finding prose, private process logs or local staging paths are committed. ADR not required: this consumes canonical owner contracts through the existing bounded Health model; it introduces no sibling policy or publication authority.
