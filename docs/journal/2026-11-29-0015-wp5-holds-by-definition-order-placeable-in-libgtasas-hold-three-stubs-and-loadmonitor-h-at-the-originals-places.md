# 2026-11-29: #3751 (wp5) holds by definition order: Placeable's destructor held as libGTASA's, three stubs and LoadMonitor.h at the original's places, and what's left of WP5

**Asked (maintainer, cpo5's WP5 brief, #3751 [7247668144](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7247668144)):**
holds by libGTASA's definition order in MemoryMgr, Frontend, script12, AEDataStream, Placeable, watercannon, QuadTree,
hud, Game and script's LoadMonitor row, with TaskAnims and StencilShadows time-boxed. Land backed moves; report an
invented hold construct with its byte value instead of landing it; write a `.pch` row down for WP6.

**Answer:** five units move, same bytes. On main 754165572 (976d19b1c's code):
- copies out of order (seq2) **230 → 222**, own functions out of place **9 = 9**;
- LINK 7 image **88,842 → 87,781** bytes differ (patched **85,938 → 84,877**), -1,061;
- `.text` in place 0x4184ea → 0x4186f4 bytes; `.rdata` and `.data` the same;
- `.bss` the same in all 473 objects (bssdump), every function's bytes the same, and the build `matches`.

## What moved

Each change is a definition or include fitted to the original's layout (the maintainer's ruling, 2026-11-28 12:43Z,
#3750), with its comment in the file. Each was found with a trial compile of the unit (cl 13 under the unit's own
`.pch`, the copies' and own functions' order against the original's addresses, `.bss` order and own functions' bytes
compared), then built.

| unit | change | copies | image bytes of the object |
|-|-|-|-|
| Placeable.cpp | `~CPlaceable` ahead of RemoveMatrix, as libGTASA's DIEs have it (Placeable.cpp:394 against :590), so it waits for its callee; FreeStaticMatrix ahead of it | 2 → 0 | 877 → 0 |
| Frontend.cpp | EmptyFrontendFunction2 (the 572e90 stub) ahead of GenericGameStorage.h: the original has GetSlot's copy (572eb0) after it | 4 → 3 | the same (its other rows shift the run) |
| script.cpp | LoadMonitor.h after TaskCarAccessories.h: EnableAmbientCrime's copy (463720) after SetIsWarpingPedIntoCar (4636f0), ahead of stuck_car_data() (463730) | 11 → 10 | 1,638 → 1,625 |
| hud.cpp | IsInRange10To15 (the 588800 stub) ahead of user.h: the original has onsctime.h's GetColourID, GetWeaponAmmoInClip and GetSkipAim after it | 3 → 0 | 36 → 0 |
| StencilShadows.cpp | nullsub_449 (70f9a0) ahead of AreStencilShadowsEnabled, whose copy the original has after it (70f9b0) | 1 → 0 | 1,488 → 1,432 |

- **Placeable**, in detail. libGTASA defines the destructor right after the constructor, before RemoveMatrix, which it
  calls. So it waits a pass, and CMatrixLinkList()'s copy comes ahead of it, as at the original's 54f440 and 54f490.
  AllocateStaticMatrix and AllocateMatrix follow, then `??_G` (54f5d0) and SetMatrix. libGTASA's exact order (the
  destructor after the constructor) puts matrix.h's CMatrix(float) (54f050) one place early, ahead of FreeStaticMatrix:
  the destructor's IL ahead of FreeStaticMatrix takes FreeStaticMatrix's offset past that `.pch` record. With
  FreeStaticMatrix and the destructor just ahead of AllocateStaticMatrix, all 47 rows are in place.
- **StencilShadows** reads 710d50 (count-fragile). A swap of two definitions costs it no symbols: `count-windows.py
  --only StencilShadows` gives -8..+8 after the change.

## What has no backed lever (WP5's other rows)

- **MemoryMgr (6 copies, ~3 KB with the SecuROM refusals).**
  - CMemoryHeap's GetMemorySize, GetBlockSize and GetBlockId sit at the head of ours, after GetLargestFreeBlock. That
    pushes every own function by 0x30, Malloc and Free with them, and that's what the refusals in ColModel, pathfind and
    record follow. The original has the three after the CStack run (72f610-72f630), ahead of InternalRealloc.
  - In-class bodies come out at their body's place whatever calls them (cpx's m1/m3). libGTASA has all three in the
    class (MemoryHeap.h:126-129), with no call inside (lines.py: only :128's columns in RegisterMalloc). So no unit order
    moves them.
  - libGTASA's definition order (InternalRealloc ahead of Malloc and Free, MallocFromScratchPad ahead of
    MallocAlignFromScratchPad, RegisterMalloc and RegisterFree after InitMemoryTracking) was trial-compiled. It makes
    InternalRealloc wait on Free, so the CStack copies come ahead of it, as in the original. But RegisterMalloc and
    RegisterFree stay in cl's first pass, and PushMemId and PopMemId come after MallocAlignFromScratchPad: 4 own
    functions out against 0. Not landed.
  - The original's order needs InternalRealloc, RegisterMalloc and RegisterFree all held, with the three statics
    held ahead of them. Nothing in libGTASA's text holds RegisterMalloc or RegisterFree.
- **Frontend's GETTIMEINMILLISECONDS and CMousePointerStateHelper() (574340, 574330)** come in the original right
  ahead of CMenuManager(), the last function of cl's first pass, as held copies. Ours has them at the head. The first
  inlines Timer.h's GetCurrentTimeInPauseMode, the second is Pad.h's in-class body. For WP6, this is Timer.h's (and
  Pad.h's) `.pch` offset past their bodies' offsets. Moving the three globals ahead of CMenuManager() changes `.bss`.
  CRenderer::SetLodDistanceScale (572ea0) is Renderer.h's `.pch` row.
- **script12's IsCamTrackScriptRunning and IsCamMoveScriptRunning (474870, 4748a0)** are Camera.h bodies that inline
  CTimer::GetTimeInMilliseconds. The original holds them after std::swap, at the end of the first pass, and ours
  doesn't. That's the same "Timer.h later" bound for WP6 (with AEStaticChannel_PC's, cpx).
- **QuadTree (5 copies).** With InSector in libGTASA's place (after FindSector, QuadTree.cpp:355), it waits in ours on
  CRect::DoesIntersect's `.pch` record. GetAllMatching(CRect) and ForAllMatching(CRect) then wait on it: 3 own
  functions out. The original has DoesIntersect at the head (5524e0) and InSector in the first pass. For WP6, that's
  Rect.h's record below InSector's offset. The 4 CPool getters follow InSector.
- **Game (4 `<std>` copies):** they're interleaved with TidyUpMemory and ShutDownForRestart in the original. They're real
  copies (deallocate, `_Ptr_cat`, `_Destroy`, destroy, read from the bytes), so no naming among identical bodies fits.
  Not worked out (cpx, std).
- **AEDataStream (2):** the three `mov eax, ecx; ret` interface constructors are unreferenced identical bodies. Ours
  writes the second one after Release, while the original has one after AddRef. No placement of the constructor
  helps (19 positions trial-compiled). Renaming the copies would only move the count, not a byte.
- **watercannon (2):** CVector()'s `.pch` gap (hld3, hld5).
- **TaskAnims' `~CTaskComplexPlayHandSignalAnim`:** none of its 26 definition places holds it (trial-compiled), so
  it's the `.pch` (hlb).
- **StencilShadows' 711160 and 7111f0:** they wait in ours after RemoveStencilShadow, not in the original. They call
  only inline bodies (TransformIntoWorldSpace, GetColModel), so it's a precompiled record's offset again.

## Next

- WP6: the `.pch` bounds above. Timer.h past Frontend's and script12's Camera.h bodies, Rect.h ahead of QuadTree's
  InSector, and Placeable's CMatrix(float) between FreeStaticMatrix's two offsets.
- MemoryMgr's three statics are worth ~3 KB. Only a header form (not libGTASA's) or the `.pch` could move them.
