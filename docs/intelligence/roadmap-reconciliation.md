# Roadmap source reconciliation — unapplied proposal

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
