# Roadmap source reconciliation — conservative source correction

## Current candidate — 2026-12-13

Functional source `bc6072956b23b96dc71758472e0ad995918bfe0d` applies only the two state lines below:
REL-Q03 becomes `planned` rather than declaring unsupported readiness. REL-Q02
remains `active`; every ID, edge, outcome, criterion and authored manifest date
is unchanged. Current native admission retains all16steps, reports stale intent
and leaves ordinary evidence-adoption warnings explicit. The workflow default
can therefore request Roadmap without bypassing validation. This conservative
correction supplies no human ADR disposition or completed roadmap acceptance.
See [exact current qualification](native-upgrade-2026-12-13.json).

## Retained unapplied proposal observation — 2026-12-10

The following describes the earlier source boundary. Its statement that the
patch was unapplied remains historical; the current candidate above applies it.


Exact Relay05bf fails `EGO-INTEL-ROADMAP-STATE-001` at REL-Q03: declared `ready`
depends on REL-Q02, which remains `active` with unchecked reconciliation criteria.
The native collector correctly denies that selected source. The three ordinary
adoption warnings are not the failure. No local policy was weakened.

[The concrete review patch](roadmap-readiness.review.patch) changes only
REL-Q03's machine-comment and visible state from `ready` to `planned`. It is
**not applied**. It preserves REL-Q03/REL-Q02 IDs, the dependency edge, all source
outcomes/criteria and historical evidence. It demotes an unsupported readiness
claim rather than inventing REL-Q02 completion or dropping the dependency.
Review whether `planned` or an owner-declared `blocked` disposition best reflects
intent, then record the actual current reconciliation before applying any patch.
Do not mark an old manifest date fresh without a genuine authored review.

The default source workflow leaves Roadmap uncollected. Selecting its Roadmap
input still fails closed until a reviewed source revision passes the unchanged
validator. After any approved reconciliation, collect/build the actual new
revision and retain a new receipt; current base proof is not transferred.

A temporary local review branch applied exactly this two-state-line patch to
actual source05bf. Native collection/normalization passed at local unpublished
proposal commit `6a200ab6856602a3a583ffb60990eca18badaa56`, receipt SHA256
`c397c10e371de08f134a06399ac7f5d0939c86dffde9f595f21e5e14fd32da58`
at `2026-12-10T05:18:40Z`. The consumer branch still does not apply the patch.
This proves the narrow source repair is technically sufficient at that proposal;
it is not a provider run, accepted intent, live URL or completed roadmap.
