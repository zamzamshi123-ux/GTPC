# 2026-11-12: GetSkillStatIndex matches, and the rest of na10's six (na10)

**Done:** `CWeaponInfo::GetSkillStatIndex` (743cd0, WeaponInfo.cpp, #331) matches. It was 40 bytes off through n3c2, gp3d
and earlier, all in the switch's default, which in the original reloads the argument. The switch has no default:
no weapon the range test lets through misses a case, so the local is left unset there and cl gives it the argument's
slot. The cases are written as the weapons whose skill stats they share (`WEAPONTYPE_MICRO_UZI - WEAPONTYPE_PISTOL`,
`WEAPONTYPE_SNIPERRIFLE - WEAPONTYPE_PISTOL`), which is what 6 and 12 are. No FAKEMATCH: leaving out a default no value
reaches is ordinary code. gp3d had found a match with the default left unset plus a dead store, and not kept it; the
store isn't needed once the default goes.

**Left, with notes in their comments:**
- `CVehicleModelInfo::CreateInstance` (4c9680, 9 bytes): 0 to 56 declarations ahead don't move its two slots.
- `CCam::Process_DW_HeliChaseCam` (51a740, 6 bytes): 0 to 63 declarations ahead change nothing, and the new allocator
  log (#2036) colours `this` and `curTime` as the original does; what differs is where they're reloaded after a call.
- `FireOneInstantHitRound` (73af00, 20 bytes): two scheduling spots, neither moved by the forms tried.
- `CCam::Process_DW_PlaneCam2` (51cc30, 18 bytes): read, nothing new tried.

**Learned:** docs/symptoms/2026-11-12-1608.
