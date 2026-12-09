# 2026-12-04: weapons and the jetpack cast shadows (GTA_FIXES, from SilentPatch, spI, #5007)

**Done.** SilentPatch's "weapons and a jetpack now cast proper shadows" (SilentPatch for GTA SA, MIT, by Silent, used
with his permission), rewritten as plain source under `GTA_FIXES` in `CShadowCamera::Update` and
`CRealTimeShadow::Update` (RealTimeShadow.cpp).

**Cause, in our source.** A ped's real-time shadow is drawn by `CRealTimeShadow::Update`, which renders the ped's clump
into the shadow camera through `CShadowCamera::Update(RpClump *)` and nothing else. The weapon in the ped's hand is a
clump of its own (`CPed::m_pWeaponClump`), placed on the hand bone and drawn only later, by
`CVisibilityPlugins::RenderWeaponPedsForPC`, and the jetpack is the jetpack task's clump, drawn by
`CTaskSimpleJetPack::RenderJetPack` from `CPed::Render`. Neither is in the shadow camera's picture, so on PC a ped's
shadow has empty hands and no jetpack. (The mobile version passes the player ped to its shadow camera and draws the gun
and the jetpack there: libGTASA's `CShadowCamera::Update(RpClump *, bool, CPed *)`, Android's text.)

**The change.** Under `#if defined(GTA_FIXES)`: `CShadowCamera::Update(RpClump *)` takes the ped too (`NULL` for
anything else), and after the ped's clump it draws the weapon, placed on its bone as `RenderWeaponPedsForPC` places it
(the parachute on the spine, the second of twin pistols in the left hand), when `CPed::Render` would draw it, and the
jetpack through `RenderJetPack`. The weapon's atomics are drawn untextured and unlit like the ped's, their flags changed
only once instanced (SilentPatch's care), and a hidden gun flash is skipped. Vehicles and objects are drawn as before.

**Next.** The other shadow items of #5007's Visuals list.
