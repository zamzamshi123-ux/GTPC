# 2026-12-04: enemies aren't too accurate after the player was in a car (GTA_FIXES, from SilentPatch, spD, #5007)

**Done.** SilentPatch's "AI accuracy issue" (SilentPatch for GTA SA, MIT, by Silent, used with his permission),
rewritten as plain source under `GTA_FIXES` in `CWeapon::TargetWeaponRangeMultiplier` (Weapon.cpp). SilentPatch hooks
0x73B3AE, the load of the target ped's `m_pMyVehicle` in that function (0x73B380).

**Cause, in our source.** `TargetWeaponRangeMultiplier` gives 3.0 against a vehicle that isn't a bike, a ped whose
`m_pMyVehicle` isn't a bike, or a ped attached to one; `FireInstantHit` multiplies the weapon's range by it, both for the
shot's length and for the distance past which a hit is dropped (and `CPlayerPed`'s lock-on range uses it too). A ped's
`m_pMyVehicle` is the last car it was in: `CTaskSimpleCarSetPedOut::ProcessPed` clears `bInVehicle` and leaves the
pointer, which only the ped's constructor and destructor, `FlagToDestroyWhenNextProcessed`, a replay and
`CGameLogic::RestorePlayerStuffDuringResurrection` (wasted or busted)
clear. So once CJ had driven a car, every enemy shot at him on foot reached three times its weapon's range.

**The change.** Under `#if defined(GTA_FIXES)`: the ped's car counts only while `bInVehicle` is set, as SilentPatch's
hook returns `m_pMyVehicle` only then. In a car nothing changes; the attached-to-a-vehicle test after it is unchanged.

**Checked.** The gates (matching build unchanged); `build.py --nonmatching --fixes` compiles the fix with cl 13.
