# 2026-11-12: GetTexturePoolsMemoryUsed matches (na10)

**Done:** `GetTexturePoolsMemoryUsed` (730660, RwCam.cpp, #321) matches. It had been 11 bytes off through four passes
(gc8, n4b, gp3e and before), with the counter and the total in each other's registers. A scratch file with 27 loop
forms showed what decides it: the global count is loaded once, into the register of the local initialised from it
last. With the pool pointer set from the global first and the counter after it, inside `if (gNumTexturePools != 0)`,
the counter gets the load's `ebx` and the total `edi`, as in the original.

**Decided:** FAKEMATCH (#2035). Reading the global three times, with the pointer ahead of the counter, is a statement
order that only works one way; the original was probably a loop none of the forms tried reproduces.

**Learned:** docs/symptoms/2026-11-12-1603. Where a value is shared by several locals, the order they're initialised
from it decides which one gets the load's register.

**Picked (na10's six, by measuring every draft in Core, Weapons, Effects, Animation, ModelInfo, RwStuff, win, Text,
SaveLoad and Collision outside the claimed ones):** GetTexturePoolsMemoryUsed (11 bytes), Process_DW_HeliChaseCam
(51a740, 6), CVehicleModelInfo::CreateInstance (4c9680, 9), Process_DW_PlaneCam2 (51cc30, 18), FireOneInstantHitRound
(73af00, 20) and CWeaponInfo::GetSkillStatIndex (743cd0, 40). The 3-byte d3d9raster.c drafts belong to the RenderWare
driver (#341), and DoTankDoomAiming, HandlePadButtonDown/Up and ApplyFriction were claimed.
