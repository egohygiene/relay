# Native host migration proposal — relay

The inspected canonical [`ROADMAP.md`](../../ROADMAP.md) at `05bf31cc932213143fbaa8ba000c78832e8c479d`
declares `publication: central` and `/roadmap/relay/`. That historical source
and every step ID/state/dependency/criterion remain unchanged in this branch.
The new workflow prepares native data and dashboard artifacts only.

The requested target is a repository-owned GitHub Pages publication at
`https://egohygiene.github.io/relay/`, with its Intelligence subtree at
`https://egohygiene.github.io/relay/intelligence/`. This is a proposed local
composition (`composed`) migration, with organization aggregation and contextual
return links retained; it is not a new deployment or DNS/CNAME selection.
Review the delivery intent and route/base-path compatibility before changing the
canonical manifest. Its old authored `updated` date must not be retimed to make
historical steps appear current.

Provider inspection reports public visibility, `has_pages: false`, Pages404 and
no repository-owned publisher. The exact manual source workflow in this branch
is executable configuration, while Pages setup remains a separate operator step:
select **Settings → Pages → Build and deployment → GitHub Actions**, after the
profile and consumer-owned complete site have been reviewed. Existing root
content and future product assets must be captured/preserved before composing
an Intelligence subtree; the shared action must never become a second site
publisher.

For the publication slice, reuse Relay's existing
`repository-intelligence-deployment-provenance` composition checks and the
exported `publication-pages`/consumer-owned Pages interface appropriate to the
reviewed complete-site contract. Do not copy another repository's deployer,
borrow private runtime evidence, infer a rollback point or emit a fictional
publication catalog. A valid static artifact is not evidence that these
independent transport/recovery/live stages occurred. Root owns any provider
configuration, explicit deployment and actual receipt qualification.

The rollout row remains source-prepared/locally-qualified and publication
unconfigured. Its canonical central profile is not silently marked migrated.
