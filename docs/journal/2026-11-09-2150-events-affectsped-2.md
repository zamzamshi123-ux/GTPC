# 2026-11-09: four more of Events.cpp's AffectsPed overrides (#36)

**Done:** `CEventSeenPanickedPed::AffectsPed` (4b53c0) and `CEventAcquaintancePedHateBadlyLit::AffectsPed` (4afa90) match, from Android's source. `CEventVehicleDamage::AffectsPed` (4b1a00) and `CEventPotentialWalkIntoFire::AffectsPed` (4b6890) are drafts, each off only in where an epilogue goes, as are #1349's two drafts.

**Learned:** the symptom file, a negated `||` that puts `return true` inline. The four drafts all differ in where an epilogue goes. In three of them (GunShot, WalkIntoPed, WalkIntoFire), the original pushes a register after the early tests and gives those tests a `return false` epilogue of their own. In VehicleDamage, the shared `return false` sits ahead of the last line's 0/1. None of the rewrites tried moved them.

**Next:** the rest of #36.
