# Native declared graph canary

Refs [Relay #148](https://github.com/egohygiene/relay/issues/148).

The [bounded native record](evidence/dependency-graph-native-2026-12-13.json)
qualifies the existing public dependency collector, Observatory normalization,
Dependencies route and dashboard connection graph at immutable Relay
`936927924b2288b39e9fca9a6c9e9068775e02bb`. It is local source/render acceptance;
provider artifacts and consumer publication remain separate.

## Exact source and truthful graph

Hygiene `627b448f655afb2f4366654ba3ca3050389e464a` owns the public admission,
authored consumption/context mapping and boundary policies. Catalog declarations
are dated **2026-11-09** and public inventory **2026-11-09T14:06:57Z**. They remain
**stale** at the 2026-12-13 observation with the existing 30-day bound.

| Represented consumer | Selected traversal | Actual directed declarations |
| --- | --- | --- |
| EgoLint `7b4bb57f42c27eefcb9842f46bcba025ecd38a49` | Depth 2 | None outgoing; the existing empty Dependencies query remains explicit |
| Relay `936927924b2288b39e9fca9a6c9e9068775e02bb` | Depth 1 | Relay → EgoLint |
| Observatory `8c8badbf427519c94595faffecbb4b6b184d9b20` | Depth 2 | Observatory → Relay, Relay → EgoLint, and independently authored Observatory → EgoLint |

The two-hop path is traversal of direct declarations. The third edge is also
authored; it is not a fabricated shortcut. Repository execution state remains
unknown. All nine inventory domains, runtime adoption, package inference and
excluded topology remain uncollected. A `required` boundary policy does not
prove contract delivery or adoption. Consumer EgoLint source `7b4bb57` is distinct
from the existing pinned EgoLint validator runtime at `d917ea5`.

## Repeatable manual refresh

Use the [existing native source API](dependency-source-build.md) and its exact
prepared ADR runtime. Keep executable runtime and exact Hygiene Git source
outside the consumer; use a new output directory outside all three. For the
bounded chain above:

```sh
python -B -I "${relay_checkout}/actions/repository-intelligence/scripts/collect_repository_dependency_source.py" \
  --runtime "${trusted_adr_runtime}" --catalog-root "${trusted_hygiene_git}" \
  --repository-root "${observatory_checkout}" \
  --repository egohygiene/observatory --visibility public \
  --source-commit 8c8badbf427519c94595faffecbb4b6b184d9b20 \
  --observed-at "${observed_at}" \
  --public-repositories '["egohygiene/observatory","egohygiene/relay","egohygiene/egolint"]' \
  --maximum-depth 2 --output-directory "${new_private_output}"
```

Set `observed_at` to the actual UTC collection boundary. The generated
projection, snapshot and receipt are evidence, never another authored catalog.
Preserve denials before retrying. Inspect the authenticated public rows, direct
edges, selected policy evidence, exact source, owner pins, scope, hashes and both
source clocks in the receipt. An unvisited selector has no output effect; an
unknown selected root, absent owner object or incompatible runtime denies
admission.

For the standard shared source-build path, select `--collect-dependencies` on
`prepare_repository_sources_build.py`, supply the trusted runtime, exact
consumer identity/revision/observation and optional `--dependency-catalog` Git
source. Its existing depth-one default is unchanged. The EgoLint canary executes
that path and retains its stale dependency receipt and nine uncollected
inventories. Explicit depth-two review uses the collector API/CLI above; this
checkpoint adds no action input or automatic source selection.

## Existing renderer and publication handoff

The chain snapshot was supplied through the existing `observatory-snapshot`
input to the immutable shared action. Its checked-in stages rendered and
validated the complete native bundle twice from differently named checkouts.
All 33 files and the manifest were byte-equal. Original tracked consumer source
was unchanged; derived transport stayed in private untracked staging.

Dependencies keeps all three source-linked relationship records in static HTML.
The dashboard's existing connection graph preserves their stable IDs and
directions, with its node selector, inspector, keyboard zoom/reset/fit and
source-linked static directory. Desktop, mobile and 320-pixel no-JavaScript
checks passed without overflow or browser errors. EgoLint's separate empty
query stays readable with keyboard/no-JavaScript access and explicit unknown
coverage; it is not ecosystem health.

For an authorized consumer integration, collect freshly against the exact site
source, retain the source receipt and immutable generated snapshot, then pass
that snapshot to the same reviewed shared action. Preserve its existing static
site with the existing baseline/composition/provenance checks. The consumer's
sole publisher retains deployment, rollback and live byte verification.
Qualify those actual refreshed public bytes separately before claiming hosted
acceptance. This record installs no workflow, schedule, site, registry or new
coverage domain and does not close #148 or Hygiene #36.
