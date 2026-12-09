# 2026-11-14: solo21, `CShopping::GetShopLoaded`, and what the accessor-shaped copies left need

Follows [the unit pass](2026-11-14-0438-solo21-still-asm-copies-units-and-emitted-copies.md), which left about 100
still-asm copies that aren't bare `ret`s.

**Done:** 463710 (`mov eax, offset CShopping::ms_shopLoaded`) is `CShopping::GetShopLoaded`, accepted from script10.cpp,
the only object that emits it (its `CShopping::GetShopLoaded()` call, Android's line). It's the only function in the exe
with those bytes, and it sits in script.cpp's run, so the original's script.cpp used the accessor somewhere Android's
script.cpp doesn't; the row's unit stays script.cpp.

**Looked at, no change:**
- 4a1340 and 4a1360 (fxEmitter.cpp's head) are Android's `CMaths::SinTabel`/`CosTabel`, which take radians: `fld arg`,
  `fmul` 256/2pi (85a778), for the cosine `fadd` 64.0, `__ftol2`, `and eax, 0FFh`, `fld ms_SinTable[eax*4]`. Our Maths.h
  takes 256ths of a turn instead (fxEmitter.cpp and WaterLevel.cpp multiply before the call), because sprite2d.cpp's
  matched `CSprite2d::DrawCircleAtNearClip` indexes the table with an angle multiplied once at the assignment.
  With Android's bodies, sprite2d.cpp's calls would multiply a second time. So the original's sprite2d.cpp didn't reach
  the table through these two, or not with that angle; until that's known, the copies stay in asm.
- 492cb0 `CEffectUserList::AddUserByType` (aliased from script9.cpp): script9.obj's copy, from the same text as
  Android's 2DEffect.h, has `i` and `bFoundSlot` in each other's registers (eax/dl against edx/al). A near miss in a shared
  header inline.
- 46af10 `~CTaskSimpleSetCharDecisionMaker` (`jmp ~CTaskSimple`) isn't emitted by script10.obj, nor referenced.
- 7467d0 and 746800 (osw.cpp): 746800 is SecuROM marker code (labels storing their own addresses through `ebx`, the
  magic constants 937502a4h/cc2f0ab3h, `GetCurrentThread`); 7467d0 sums 24-bit dwords over a range, with nothing
  referencing it. Neither is cl's from C.
- No Android header has an accessor returning `CVehicleModelInfo::ms_linkedUpgrades` (4073c0),
  `CWorld::ms_listMovingEntityPtrs` (5329f0), `CWorld::ms_listObjectsWithControlCode` (59f040) or
  `CVisibilityPlugins::m_alphaEntityList`/`m_alphaUnderwaterEntityList` (5531a0, 5531b0), so they have no name.
  `CStreaming::GetStreamingBufferSize` is Android's, but 5a4120 shifts by 12 where Android's returns the count as it is.

**Next:** the remaining accessor-shaped copies, one class at a time against Android's header and the file now named as
their unit.
