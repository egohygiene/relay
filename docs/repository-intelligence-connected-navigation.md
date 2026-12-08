# Connected public Intelligence navigation

Refs [Relay #101](https://github.com/egohygiene/relay/issues/101),
[organization #15](https://github.com/egohygiene/.github/issues/15) and
[website #27](https://github.com/egohygiene/egohygiene.io/issues/27).

## Return from repository to organization

The existing Repository Intelligence action accepts an optional
`organization-dashboard-url`. Select the canonical public HTTPS Intelligence
root explicitly; Relay does not discover it from a repository name. Public
consumers receive an Organization overview link on every page, including the
analytics dashboard and public Identity gallery. Omitted input preserves the
existing experience. Private, internal and unknown consumers cannot opt into
this public return path.

The initial static link carries the canonical repository and current view.
The optional local script preserves bounded `q`, `state`, `evidence` and `entity`
context, including changes made after initial loading. Repository and organization
graph identifiers are different, so graph selection IDs do not cross that
boundary. Shared repository navigation retains incoming repository/evidence
context through module changes. Normal links remain available without scripts.

The deterministic `organization-navigation.json` is transport configuration,
not a registry, approval or publication receipt. Native bundle validation admits
only its exact target and known context, checks local script/stylesheet bytes,
requires one bound return on each page, and preserves Identity's exact gallery
derivation through the same optional page transformation.

## Existing source inputs for custom-host navigation

The organization static-intake action/CLI accepts two optional source/hash pairs:

- `navigation-directory` and `navigation-directory-sha256`: the existing
  `egohygiene.repository-dashboard-directory/v1` projection, for its exact roots.
- `navigation-publications` and `navigation-publications-sha256`: the existing
  `egohygiene.website.repository-publications/v1` catalog, for its explicit
  canonical surface list and root.

Each pair is required together. A trusted controller independently selects
the owner source revision, path and exact file hash. It must bind that selection
at both retained review and publication preparation; candidate exports cannot
authorize their own anchors. The CLI refuses source files under the candidate
directory or destination. No source file or raw hash is copied into public
output, and the unchanged intake receipt does not by itself establish policy
transport authenticity. Keep the actual selection in the existing controller
record and reviewed workflow inputs.

The native adapter filters nonpublic identities before examining row URLs or
provenance. It checks immutable source/config/run references and source clocks,
then uses the existing pinned Hygiene repository route registry to resolve
explicit publication surfaces. The directory authorizes only a root; it cannot
grant every child route by implication. Source-declared, reachable and published
remain separate owner-defined states in the UI.

The optional `navigation-as-of` selects a separately reviewed UTC assessment
clock for these source observations. It requires a selected navigation input,
cannot be in the future, and defaults to the export's existing `as_of` when
omitted. A controller can therefore use a newer directory with an older model
without changing the model, original publication times or historical assessment.
Retain that clock beside the independently selected source references and hashes
at both controller seams.

Only exact selected paths are admitted on custom domains. There is no
hostname-wide permission, URL fetch, arbitrary redirect query, credential,
nonstandard port or path-escape support. Repository deep-link keys match the
existing website convention plus shared evidence context: `q`, `state`,
`evidence`, `kind`, `entity`, `freshness`, `from`, `to`, each bounded and
unambiguous. Changed input hashes, mismatched repository
provenance, duplicate keys/rows, unsafe encodings, private rows and unrelated
origins retain denial or exclusion as appropriate.

The receiver adds the existing immutable Hygiene repository registry as a
retained JSON dependency at
`actions/repository-intelligence/contracts/repository-intelligence-routes.v1.registry.json`
(SHA256 `95c9db34dc0b66bb090bd92f89ce16cb7f850a0bbf9a47bd3d64f7ac3d0ad7f3`).
The controller must include it in the reviewed owner resource snapshot. Empty
navigation inputs keep the previous receiver behavior. Public catalog scope
and old review model clocks remain independent, exact owner selections.

Decision impact: new proposed [ADR-0011](decisions/ADR-0011-select-navigation-destinations-outside-candidate-exports.md)
records the added independent trust input. Existing ADR-0007/0010 remain the
governing sibling and deterministic-bundle boundaries. No human disposition,
publisher, permissions, job graph, release or live publication changes here.
