# Repository Intelligence Static Intake

This experimental, offline action verifies the website owner's portable
organization Intelligence export and stages exact review bytes. It downloads
nothing, executes no candidate code, and grants no publication authority.

The producer owns the export contract and route inventory. Observatory remains
the model owner; Hygiene remains the public inventory and policy owner. The
consumer chooses the exact producer artifact and an intended origin/mount.
Accepting this review contract does not admit a Hygiene site declaration,
approve the proposed `.github` hosting transition, or change canonical roles.

## Inputs and outputs

The transport inputs are required:

| Input | Meaning |
| --- | --- |
| `archive` | Local, raw ZIP downloaded by a separate trusted caller |
| `archive-sha256` | Exact ZIP digest, 64 lowercase hex characters |
| `manifest-sha256` | Exact `export-manifest.json` digest, 64 lowercase hex characters |
| `producer-commit` | Full 40-character `egohygiene/egohygiene.io` source commit |
| `origin` | Explicit intended public HTTPS origin, without trailing slash |
| `base-path` | Intended directory mount, for example `/.github/` |
| `output-directory` | New local directory under an existing trusted parent |
| `export-profile` | Optional closed profile `v1` (default) or `v2` |

Optional pairs select existing public owner navigation sources independently
from candidate exports: `navigation-directory` / `navigation-directory-sha256`
and `navigation-publications` / `navigation-publications-sha256`. The directory
admits exact root destinations; publications list the explicit child surfaces.
Both trusted controller seams must retain immutable source revision/path and
file hashes. Empty pairs retain the original external-link profile. The
[navigation guide](../../docs/repository-intelligence-connected-navigation.md)
describes the privacy, canonical-route and bounded-query rules. These inputs
grant no deployment authority and their raw hashes/counts do not enter receipts.
Optional `navigation-as-of` binds their separate reviewed UTC assessment clock;
it requires a selected source, rejects future clocks, and defaults to the
unchanged model `as_of`. It does not refresh model or publication evidence.

The outputs are `review-directory`, `site-directory`, `receipt-path`,
`receipt-sha256`, and `publication` (always `review-only`). The directory contains
the unchanged `export-manifest.json`, only its declared `site/` bytes, and a
separate `intake-receipt.json`. An existing destination is rejected. File modes
are private local review modes; the receipt records no upload or deployment.

Pin this action to a reviewed full Relay commit. A calling workflow needs no
permissions for the intake itself. A separate artifact downloader must prove the
exact public producer repository, source commit, workflow path, event, branch,
run and attempt, artifact name/ID/digest, and unexpired status. Select the exact
expected manifest digest independently; a hash extracted from the candidate
establishes byte consistency only. Preserve that transport evidence beside the
ordinary review artifact. Never treat this action's success as that proof.

## Local review

The stdlib-only CLI also accepts `--directory` instead of `--archive`:

```bash
python3 -I actions/repository-intelligence-static-intake/scripts/static_intake.py \
  --directory /absolute/path/to/producer-export \
  --manifest-sha256 "$REVIEWED_MANIFEST_SHA256" \
  --producer-commit "$REVIEWED_PRODUCER_COMMIT" \
  --origin https://egohygiene.github.io \
  --base-path /.github/ \
  --output-directory /absolute/path/to/new-review
```

Directory mode has no ZIP digest and cannot prove which downloaded archive
contained the bytes. Both modes reject symlinks, special files, ambiguous paths,
extra files, invalid UTF-8 text, duplicate JSON keys, unrecognized fields,
resource escapes, missing routes, and mismatched expected identities or hashes.
The action supports ZIP mode only. No token, package installation, Git checkout,
producer import, browser, or application runtime is needed by the intake.

## Verification boundary

The producer's closed manifest and exact 39-route fixture are byte mirrors bound
to an immutable owner source in `contracts/export-owner.v1.lock.json`. The
review-only profile includes the existing 19 canonical organization Intelligence
pages, their aliases and root redirect, plus `404.html`, empty `.nojekyll`, and
local hashed assets. It excludes general website/store/business routes, CNAME,
source maps, service workers, inline scripts and external markup/CSS resource origins.
The producer schema's exact historical public catalog authenticates every
selected repository and the admission digest. An empty admitted selection is
valid and supports the explicit unavailable skeleton.

This intake explicitly selects the existing Hygiene `49639c1` / `af9c7186`
public admission contract through
[`public-catalog-admission.hygiene-49639c1.v1.lock.json`](contracts/public-catalog-admission.hygiene-49639c1.v1.lock.json).
The lock is byte-identical to the prior selected Relay `d15cacd` lock and is
hash-checked before use; the existing historical public mirror is independently
authenticated by the shared native helper. A private helper instance selects
these resources, leaving the shared collector's newer default unchanged.
Otherwise that unrelated default update makes an unchanged producer contract
fail before markup inspection. This compatibility selection does not refresh
the old catalog or admit a new identity. The original owner/observation clocks,
public roster and schema remain authoritative.

The bounded intake allows at most 256 site files, 16 MiB per file and 64 MiB of
site bytes. ZIP input is read in place with no extraction and has separate entry,
compression, and archive limits. It never preserves candidate executable modes.
All text HTML/JS/CSS/SVG must decode as strict UTF-8. Generated HTML must carry
the exact restrictive CSP before resources and use the fixed canonical routes.
Inline SVG and React style attributes have a bounded static profile. Local
resources must name inventoried hashed assets; public hyperlinks may name only
the admitted public GitHub repository roster or its project Pages destinations.

### Browser identity metadata

Existing exports with the original exact CSP remain accepted unchanged. An
identity-enabled export may use that exact policy followed only by
`; manifest-src 'self'`. This admits a local browser identity manifest while
retaining the original network, object, frame, worker, form and script limits.
No other CSP variation is accepted.

The head may declare an `apple-touch-icon` pointing to an inventoried 180px PNG
and one `manifest` link with no credential or cross-origin attributes. Browser
manifests use `assets/identity/site-<sha256>.webmanifest`; their full digest must
match the file name and export inventory. The closed metadata includes only a
bounded name/short name, the exact mounted Intelligence overview as `id` and
`start_url`, the exact target base as `scope`, `display: browser`, hex theme and
background colors, and two local PNG icons at 192px and 512px. Each icon has
`purpose: any` and a digest-named identity resource whose PNG header dimensions
match its declared size. Image decoding and visual approval are separate checks.

External resources, escaped mounts, arbitrary launch routes, maskable claims,
shortcuts, related applications, service workers and installability metadata
remain outside this profile. These restrictions do not prohibit a consumer's
separately owned application identity; this action reviews only the bounded
organization Intelligence export. A digest-named
`assets/identity/notice-<sha256>.txt` may retain the selected artwork's notice;
it must be bounded strict UTF-8 without NUL or other non-text controls.

An asset digest authenticates bytes, not arbitrary JavaScript behavior. Static
HTML/CSS checks and a bounded literal module-edge diagnostic do not prove that a bundle is safe to
execute or that it contains only the intended application modules. The CSP
blocks resource-network and worker capabilities within its browser support;
this intake does not execute it or claim a browser sandbox. The producer's
isolated entry/module boundary, immutable artifact provenance and later browser
qualification remain required review evidence. Intake never fetches hyperlinks.
The import diagnostic rejects recognizable external/unlisted literal edges;
lexical uncertainty or its 500,000-token budget ends that diagnostic. It is not a
JavaScript parser or a proof that all computed, template or module edges are
local. The receipt labels it `diagnostic-only`; the mandatory CSP and HTML
resource checks do not depend on that diagnostic succeeding.

`models.*.state=available` means the producer admitted a compatible normalized
input, even when that input explicitly reports unavailable or partial evidence.
Freshness and evidence gaps stay in the rendered pages. Presentation hashes are
producer declarations: no normalized model JSON is exported or replayed here.
The receipt explicitly records `producer-declared-not-replayed`,
`script_execution=not-performed`, `browser_qualification=unavailable`,
`hosting_transition=not-admitted`, and `deployment_authorized=false`.

The focused native profile tests are
`python -m unittest discover -s tests -p test_static_intake_identity.py -v`.
They cover all 39 routes, historical CSP compatibility, rehashed unsafe
manifests, PNG dimension mismatches, credential-bearing head links, public
scope denial and a changed compatibility lock. A source-qualified local export
is still distinct from retained provider acquisition, publication, browser
acceptance, recovery and full repository CI.

Refs egohygiene/.github#41.

## Organization roadmap v2 profile

The explicit `v2` profile admits the website-owned export manifest v2 and emits
static-intake receipt v2. Its immutable owner lock selects website
`249c66635c1a48e08261d8c25bea6368fe24dadc`; the 39-route inventory is unchanged.
Select it with action input `export-profile: v2` or CLI `--export-profile v2`.
The default v1 profile retains its original resources and cannot admit v2 bytes.

The independent top-level `organization_roadmap` binding preserves the native
Observatory schema, owner revision, input and presentation digests, state and
original source clock. Available or partial models require complete identities;
unavailable, incompatible and error models retain null identities. The existing
`models` and `module_as_of` objects stay closed to Core, Audits and Sanity. Native
roadmap intent does not become a new Core domain, registry entry, provider status
or human approval.

The v2 receipt preserves the original clocks and binding alongside unchanged
producer bytes. It uses the same closed markup, resource, public-admission and
navigation checks; no HTML, CSS or script allowlist was expanded. A separate
consumer-owned verifier must join the authenticated selection companion to this
exact manifest. This action still neither authenticates transport nor replays
native model normalization.

The [local qualification](../../docs/evidence/organization-roadmap-v2-static-intake-2026-12-13.json)
records actual populated-v2, absent-v2 and legacy-v1 native exports from that
website source: all 53 files and 39 routes pass, with every producer byte
preserved. Thirty focused controls cover profile crossing, source/clock/digest
mismatch and sanitized private denial. These directory proofs have no hosted
artifact identity and establish no publication, recovery or live acceptance.
