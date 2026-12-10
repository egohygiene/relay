# Native Health in the canonical source plan

This checkpoint implements [#151](https://github.com/egohygiene/relay/issues/151)
using the existing source composer and the separately owned
[#150](https://github.com/egohygiene/relay/issues/150) native report bridge.
It does not introduce a collector pipeline, generated-view merge, publication
authority or additional Repository Intelligence coverage domain.

## Explicit inputs

The existing composite and reusable `source-captures` interface accepts a typed
`native_health` entry in its closed data-only capture plan:

```json
{
  "schema": "egohygiene.relay.source-capture-plan/v1",
  "native_health": {
    "report": "native/run.json",
    "selection": "native/selection.json"
  }
}
```

Paths are relative to the admitted capture root. The source-plan CLI also accepts
`--native-health-report` and `--native-health-selection`. Explicit flags and a
plan entry cannot select the same input twice. Runtime acquisition replays the
original plan, rather than its expanded arguments. Existing Work, normalized
Health and Releases selections keep their current contracts and paths.

The [selection schema](../actions/repository-intelligence/schemas/native-health-selection.v1.schema.json)
requires repository, source commit/tree, exact producer revision, report/policy/
executable SHA-256 selections, capture state and maximum age. These expected
values come from the independently retained producer execution and caller
selection; a report cannot authenticate its own source or executable assertion.
The caller authenticates the actual executable and captures the original bytes.
The composer independently resolves the selected Git commit's tree.

Public membership is authenticated before selection/report reads or digests.
Observed reports must match every source and integrity selection. Missing,
unavailable, failed, cancelled and skipped captures use `report: null`, with all
three expected digests null. They never create clean findings. A rejected
observed report denies the source build, clears prior projection/snapshot/receipt
outputs and retains a closed native diagnostic without raw source excerpts.

Same-run artifact transport still limits each JSON input to 1 MiB. The direct
native bridge supports reports up to 8 MiB; a larger report is not implicitly
admitted through the smaller artifact boundary. No transport limit was widened.

## Composition and provenance

`native_health` identifies a source adapter inside the build receipt. Its graph
uses the existing `check` entities and `checks` coverage domain. Execution and
policy findings remain independent facets. Observe-mode process success cannot
erase findings, and one selected producer cannot establish the full check
inventory. A legacy Health inventory combined with native evidence remains
conservatively partial, retaining older clocks, staleness and missing sources.

Canonical ADR, Roadmap and check records are composed by stable identity before
final owner normalization. Conflicting records, mixed commits/observations and
incompatible runtime owners fail. Existing single-domain and external-snapshot
paths keep their original selection rules. The closed native build receipt
binds the trusted selection hash, independently verified tree, bounded admission,
original check observation, common normalization runtime and projection digest.
The ordinary bundle validator revalidates this receipt with the standard library.

The native Hygiene self-consumer can link exactly the locked historical
`catalog/dependency-boundaries.yaml`, `catalog/repositories.yaml` and
`catalog/repository-context.json` owner documents when that owner is explicitly
declared. Other historical same-repository blobs/trees remain denied. This fixes
the actual cohort composition seam without admitting arbitrary old source.

Roadmap metrics say **declared complete** and **declared exit criteria met**.
Canonical declarations do not become independent verification by being rendered.

## Actual local checkpoint

Functional generator `a340f4cd5f99ef896cdae261730561b6e23f04ce` is stacked on native
Health adapter `7a4d83dfde007696e7468a8f70c25ec0e1fafc83`. The actual Identity source
`538fe98bc0136812db25a04bcb8b8296dd2bf75b` yields 37 architecture decisions, 40 roadmap
steps and two native check facets. Its clean source-bound native report retains
54 findings and observe exit zero; those findings remain visible. The original
report clock is `2026-12-10T05:25:00Z`, independently of the composition boundary
`2026-12-10T05:25:12Z`. Decisions/Roadmap inventories are observed; checks are
partial/filtered; the other six domains remain uncollected.

An explicit missing-Health selection preserves both populated canonical source
domains and reports checks unavailable. A first reused checkout contained
untracked prior build files; its dirty native report was retained separately,
not relabelled clean. The successful capture uses a fresh exact-source checkout.

The subsequent narrow owner-link correction is functional generator
`27a707183852a13a1aed1493088e8f9d74795974`. The earlier Hygiene `a340f4c` full build
still denied its two additional exact locked declaration references; that failed
receipt remains separate from the corrected profile. No consumer profile or
historical failure is silently relabelled.

Native local action stages, deterministic bundle comparison, invalid-report
cleanup and focused source/transport controls are recorded separately from
hosted workflow scheduling and artifact delivery. No hosted run, new live site,
consumer source approval, universal Health score or parent completion is implied.
