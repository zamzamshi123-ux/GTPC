# 2026-11-23: rmd, the precompiled header's declarations PC doesn't have, taken out as negative payments

**Asked:** list the declarations in the precompiled header (and Streaming.h, Pool.h) whose function or data PC doesn't
have, take them out as a cleanup and as negative count payments, and combine them with the two waiting changes:
#3258's KeyFramesInBlock (-1, needs a +1 ahead of weather.h) and #3905's hdrstop precompiled header (short after
weather.h's audio headers).

## Notes as I go

### How absence was checked

- Every PC function is in config/matched (or asm as a funclet or a protected function): all of the precompiled header's
  classes' units (streaming.cpp, Timer, Clock, FileMgr, Draw, TxdStore, AnimBlendAssocGroup, CutsceneMgr, Renderer,
  pointlights, entryexits, ColStore, sprite2d, shopping, AESoundManager) have every function matched, and what's left
  in functions.csv for them is `eh_unwind_*` funclets. LINK 7.0 runs with /OPT:NOREF (#3736), so the original keeps
  every function an object emits, called or not (streaming.cpp's three empty functions nothing calls are there). A
  non-inline function the original's source defined is in the exe; a declaration with no matched row is a function
  PC never defined.
- A scanner (header-pool.py's `decls`) over the precompiled header's include closure, in walk order, then for each
  function or static: no `(class, name)` in config/ (matched, labels, aliases, data, functions.csv in both the
  `?name@class@@` and `class__name` forms), no symbol in any build/src object (defined or referenced), and the name
  nowhere else in src/. Template members (Pool.h, LinkList.h) and in-class inlines are left out: a template member
  costs once per instance, so its price differs by unit (all of Pool.h's and LinkList.h's together moved CAESound's
  constructor by 40 more and PedGroup.cpp's key by 112 more than their 19 nominal symbols), and an inline PC may have
  inlined can't be shown absent.
- libGTASA (Android's tools/defsites.py, via header-pool.py's `defined`): all but GetModelCDName are declared-only there
  too; most were added here as count payments under #2103, #3499 and carai's precompiled-header payment, which the
  maintainer's ruling (PC must have the thing) no longer allows.

### What PC doesn't have, ahead of weather.h (taken out here, 63 symbols)

Each: no matched row, label, alias, data row or object symbol, nothing in src/ names it, and what libGTASA does with it.
Costs are header-pool.py's; together they measured -63 (il-dump.py, PedGroup.cpp, CAESound's constructor 11204 to
11141, CTaskComplexSequence's 47937 to 47874).

| Header | Declaration | Cost | libGTASA | Note |
|-|-|-|-|-|
| Clock.h | SetMillisecondsPerGameMinute(uint32), GetMillisecondsPerGameMinute() | 3 | declared only | carai's payment |
| FileMgr.h | GetRootDirectory() | 1 | declared only | #3499's payment |
| Draw.h | InitialiseFog() | 1 | declared only | carai's payment |
| TxdStore.h | GetSize(), GetTxdHashKey(int32), GetTxdName(int32) | 5 | declared only | carai's and #2103's payments |
| AnimBlendAssocGroup.h | SetRequiredAnimations(char **, int32), GetGroupId(), GetIdOffset() | 5 | declared only | #3499's and #2103's payments |
| Renderer.h | RenderVehiclesButNotBoats(), RenderBoats(), RenderOneFadingObject(Int32), GetFadeDistance(CEntity *, CBaseModelInfo *) | 7 | declared only | #3499's payments |
| Renderer.h | `extern float FadeDistMult` and the inline GetFadeDistMult() | 3 | Android's Renderer.cpp:87 defines it | mobile: Android's fade-distance setting; PC fades over a fixed distance (VisibilityPlugins.cpp: "PC's has no GetFadeDistMult"), and no PC data row or symbol |
| pointlights.h | RenderSmogEffect() | 1 | declared only | carai's payment |
| Streaming.h | IsModelRequested, GetModelSize, GetModelCDName, SetModelFlag, GetObjectName, DeleteVeryFarAwayRwObjects, LoadModel, InstanceBigBuildings, CheckImageSize, AssertImageSize, EnableRequestListPurge, RequestCarRecording, RemoveCarRecording, DeleteRwObjectsInOverlapSectorList, RemoveFromLoadedVehiclesList, CStreamingInfo::GetCdImage, RemoveMotorcycleCopModels | 37 | declared only, but GetModelCDName (Android defines it) | streaming.cpp is matched to its last function; ms_bEnableRequestListPurge (the data) stays: PC has it (FileLoader_overlay.cpp sets it) |

With #3258's edit (fmp's, journal 2026-11-23-1130: `GetAnimSequence(0)->IsFlagSet(ABS_FLAG_DOESNT_OWN_KEYMEM)` in
CAnimBlendHierarchy::MoveMemory, the KeyFramesInBlock declaration and body gone) that's -64 at every key: PedGroup.cpp's
CTaskComplexSequence constructor 47937 to 47873 (mod 1 both), CAESound's constructor 11204 to 11140 (the audio
headers', so 4e6f60's keys move by 64 too).

### Left in, PC doesn't have them either (the reserve, ahead of weather.h)

Measured together with the above: all of them and the 63 made -124 at CAESound's constructor, so 61 here.
- Timer.h GetDebugTimer (1); Draw.h GetLODDistance (1); Maths.h NormalizeMultErr (2); CutsceneMgr.h
  IntroTextIsActiveHack (static, never defined: 2), DisableCutsceneShadows, ProcessCutscene (1 each).
- Streaming.h: CStreamingInfo::SetNext and SetPrev (2 each; Android defines them for SortRequests, PC hasn't, as
  streaming.cpp's note says), GetMemoryUsed (1).
- Vector.h's FromDivide, FromUnitCross and Eq (3 each; the DWARF lists them as members, Vector.h's comment cites the
  order), Quaternion.h's Add and Subtract (3 each).
- specialfx.h: CBrightLight::Render and CShinyText::Render (the per-entry ones, 1 each; PC has CBrightLights::Render
  and CShinyTexts::Render), CLightFx::DrawQuad (30) and CLightFx::Render (1) (specialfx.h's own note: PC has none of
  CLightFx's functions, only the array).
- Template members, priced per unit (not uniform): Pool.h's SavePool, LoadPool, GetFreeIndex, SetFlagsValue,
  StoreInMem, CopyBackFromMem, RemoveTempMem, GetFlags; LinkList.h's GetNumFree, GetNumUsed.
They're the payment for the next change ahead of weather.h: col's COLMISSION colours (+4, journal 2026-11-23-0640-col)
is paid by any 4 of these (say GetDebugTimer, GetLODDistance and NormalizeMultErr), and all 61 with the 63 and
KeyFramesInBlock come to 125, 3 short of 128.

### Checks on the 64

- count-windows.py --shifts 0:0: all 19 fragile functions match.
- Gates on 0c41a6d88 (main 2ce0a7146): build.py `matches` (23343eaae1b8ec10, the patched exe's sha256 equal), try-func
  --all 0 failed, `--nonmatching --link-only` built, check-relocation 0 bytes differ with no pointer to explain them,
  link7.py --nonmatching --check exit 0, gen-ide.py --check exit 0, check-build-tools 0 problems. `.bss` order is in
  the matching exe.
- Rebased on main b4cff6fe7 and every gate run again on that tree: build.py `matches` (23343eaae1b8ec10, patched
  exe's sha256 equal), try-func --all 0 failed, `--nonmatching --link-only` built, check-relocation 0 unexplained,
  link7.py --nonmatching --check exit 0, gen-ide.py --check exit 0, check-build-tools 0 problems.

### After weather.h's audio headers: #3905 (44 of 45 or 46, held)

What PC doesn't have there (same checks), 44 symbols: sprite2d.h's SetMask(char *) (2), DrawTriangle (4), the two
DrawRotated (4, 12; libGTASA defines these two and DrawTriangle, PC has none of them: sprite2d.csv's CSprite2d rows),
DrawSpecialRectForSniper (6), ClipVertices (4); entryexits.h's mp_CurrentWarpEntryExit (static, never defined; the
unit's data rows are all placed: 2), CEntryExitManager::Render, GetActive (1 each), FindNearestDoorSectorList (5);
ColStore.h's GetColName (2); shopping.h's GetPricesLoaded (1). AESoundManager.h's CAESound::SetHeadroom (2) is in the
audio headers, ahead of 4e6f60's keys. Statics PC defines (WaterFog, ms_shopType, m_bForceShutdown, ColDef...) stay.

Tried on a scratch merge of this branch with origin/tpl-pch-hdrstop-wip (never pushed), weather.h's five Stored\_
statics out (no PC evidence), bLoadingScene kept, and the 44 out:
- build.py differs in 443de0 (CGangWars::UpdateTerritoryUnderControlPercentage, 6 bytes), 51a740, 52fe10 and 55a780.
  count-windows.py (against the compact exe copied over build/'s): 52fe10 matches at -3..-1 and 5f8180 at -3..+2
  (main's -1..+1 and -1..+4 moved by 2), so the units are 2 symbols short of the fit: the payment needs 46.
- SetHeadroom out too (46): every function matches but 4e6f60 (8 bytes), as SetHeadroom is ahead of its keys. Taking
  GetCdImage and RemoveMotorcycleCopModels back in to keep the keys ahead of the audio headers at -64 puts the units
  back at 2 short. Pool.h's SavePool and LoadPool out (template members) break 4e6f60, 5bd830 and 5f8180.
- So #3905 can't be paid from what PC lacks: 44 after the audio headers, against 46 with bLoadingScene or 45 without
  it. CRect::GetCenter (4) is the only other candidate there and Android's hud.cpp, Radar.cpp and sprite2d.cpp call
  it, so PC may have it inlined. The 44 stay in (they'd break main by themselves); the edit is a list here, not a
  branch.

## Learned

- A non-inline declaration with no matched row is something PC's source never defined: LINK 7.0's /OPT:NOREF keeps
  every function an object emits, so there's no "unreferenced and stripped". That makes the declarations of the
  carai, #2103 and #3499 payments (libGTASA declared-only) removable as negative payments.
- A template member's declaration is paid once per instance, wherever the instance is made, so its price differs by
  unit; header-pool.py's nominal cost doesn't hold for Pool.h or LinkList.h.
- A removal inside the audio headers (SetHeadroom) sits among 4e6f60's keys: price it on 4e6f60 alone first.

## Next

- #3905: one more symbol after the audio headers (with bLoadingScene out) from something PC has, or a change that
  costs the units -1 after them. With it, the 44 above pay the rest.
- col's COLMISSION colours (+4 ahead of weather.h): pay with 4 of the reserve above.
