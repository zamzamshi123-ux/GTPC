# A reference getter leaves no inlined entry in libGTASA's DWARF, and a friend declaration is a name in every unit

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: calls

**Symptom:** a count-fragile function matches only with an unused local, and libGTASA's DWARF (`locals.py`'s `inlined`
lines) lists no accessor where the draft calls a reference getter (#2511's rule: a getter the original didn't call is a
temporary and a locals-class symbol too many). But the missing entry proves nothing for a getter that only returns a
member's reference: it compiles to no instructions of its own, so clang leaves no `DW_TAG_inlined_subroutine` for it.
`CPed::KillPedWithCar` (5f0360) has no `GetMoveSpeed` entry although Android's text (which matches libGTASA) calls
`pVehicle->GetMoveSpeed()` there three times, and `GetRight`/`GetUp`/`GetForward` never show either; getters with code
(`CPhysical::GetMatrix`, `GetPedIntelligence`, the if/return `GetPosition`) do.

**Try:** still try the member read: `CPointLights::RenderFogEffect` (7002d0) matches without its unused local under the
if/return `GetPosition` when the directional light reads `TestColPoint.m_vecPosition.z` (Android's text has
`GetPosition().z`), one locals-class symbol (the getter's `this`) fewer ahead of the point light's camera distance.
5f0360's three `m_vecMoveSpeed` reads don't do it. Give the code access to the member without a new name in the header:
`friend class CPointLights;` in ColPoint.h is one more name in each of its 44 units and puts `CShopping::LoadStats`
(49b6a0, docs/symptoms/2026-11-14-1955-*) on one of its two failing counts; `public:` ahead of the member adds none.
