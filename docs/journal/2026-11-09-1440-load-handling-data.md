# 2026-11-09: LoadHandlingData, CVehicleAnimGroup's copies and Init_overlay's two drafts (#215)

**Done:** `cHandlingDataMgr::LoadHandlingData` (5bd830) is written from the asm with Android's names and per-line parsing:
an if chain on the first character instead of Android's `switch`, and the anim group's flags as
`(int)CMaths::Pow(2.0f, n)` per field. The flags have to be zeroed after the first `strtok`, not where they're declared.
Compiling it brings out `CVehicleAnimGroup`'s constructor (5bd420), `operator=` (5bd4a0) and `CVehicleAnimGroupData::Set`
(5bd4c0), all matching. The constructor in `VehicleAnimGroupData.h` is now PC's: two loops, zeroing the blend times with
five of the seven door offsets, then both door-time arrays, where it had a `memset`.
`CTimeCycle::Initialise` (5bbac0) matched with an `Int16` hour, the known `Int16 i` loop form. `FurnitureManager_c::GetSubGroupId`
(5bfbf0) matched as an else-if chain ending in `else` (docs/symptoms/*an-else-chain-merges-returns-forward*).

**Labels renamed:** `CAnimGroup__initAnimGroup` and `CAnimGroup__copyAnimGroup` (5b9eb0, 5b9e40, filed under
AudioEngineInit_overlay.cpp) to `_ZN17CVehicleAnimGroup3SetEaaiiPKfS1_S1_` and `_ZN17CVehicleAnimGroup4FromERKS_`,
and `timeCyc` (b79fd8) to `_ZN10CTimeCycle18m_nDirectionalMultE`, as the name check refused the old ones.

**Learned:** merging `main` broke LoadHandlingData by 8 bytes because `ModelIndices.h` gained two externs; dropping the
dead `veh = 0` fixed it (docs/symptoms/*a-header-flips-two-reloads*). It will likely break again on a header change.

**Next:** nothing left of what was claimed. handlingMgr.h was left alone, so the HEADER_CONST swap for 84cd70 is untried.
