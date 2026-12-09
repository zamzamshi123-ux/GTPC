# Untried functions in quiet chunks, round 2 (nunt2)

**Done:** re-listed the game functions with no row in `config/matched` and the chunks with no claim, release or PR
activity in the six hours before 2026-11-12 02:52 UTC (re-checked at 03:40 and 03:59), and no open PR on the file
(#1865, #1890 and our #1910 were open; #1909 had landed). 98 units were quiet at the first pass, 29 of them newly so
since #1910's pass; 17 more went quiet as the night went on. 11 functions match:

- `CTaskSimpleGetUp::MakeAbortable` (677fe0): a real function, in source but never recorded; the urgent block's
  redundant `return false` was what kept it off (symptom 0418).
- Copies whose emitter only needed writing as Android has it (the #1910 0243 symptom again): `CTheScripts::Shutdown`
  (53bb00, Game.cpp's `CGame::Shutdown`), `CPad::GetMapPadOneToPadTwo` (52d1a0, ControllerConfig.cpp's two keyboard and
  mouse tests; Pad.h gains the getter, which flips `CStats::ConstructStatLine`: the #1259 pad goes 3 -> 2, the value
  #1910 also picked), `CVisibilityPlugins::ResetWeaponPedsForPC` (53e910, Main.cpp).
- Copies the files already emit, each the only slot with its bytes in that file's run, or placed by the object's order:
  `CRect::DoesIntersect(const CRect &)` (5524e0, QuadTree.cpp), `CPool<TxdDef>`'s `GetIsFree`, `Flush` and destructor
  (731780, 731800, 731b30, TxdStore.cpp), `CCutsceneMgr::WasCutsceneSkipped` (48b560, script7.cpp, named by its
  reference), and `CPool<CBuilding>`/`CPool<CDummy>`'s `GetJustIndex_NoFreeAssert` (5d4370, 5d43a0, savegame_overlay.cpp,
  in the object's order after the EntryExit and Object ones already matched).

**Learned:**
- `gh issue list --json comments` returns at most 100 comments per issue: #36 (Events.cpp) looked quiet that way while
  its last comment was two hours old. Re-read any issue with exactly 100 comments with `gh issue view`.
- `CBaseModelInfo::IsVisibleFromDistance` (4c4310) matches as AtomicModelInfo.cpp's copy once `GetAtomicFromDistance`
  is Android's `if (IsVisibleFromDistance(dist))`, but the one Android inline added to BaseModelInfo.h flips
  `CGangWars::UpdateTerritoryUnderControlPercentage` (443de0, no pad) and `ConstructStatLine` on main; on top of #1910
  it flips `AllocateDefaultTasks` (5f8180) instead, and no #1602 pad count from 0 to 66 brings it back. Declared in the
  header and defined `inline` in AtomicModelInfo.cpp, PedGroup's pad 0 works but gangwars and ConstructStatLine flip.
  Left in asm.
- Pad sweeps need `deps/compact/gta_sa_compact.exe` copied over `build/gta_sa_original.exe` after a failed build, or
  every count "matches".

**Decided:** left anything whose name rests only on a guess at the run's order where the object's order disagrees
(Events.cpp's `mov eax, [ecx + 8]` getters), copies only a draft emits (script8/script9, script7's
`SetMissionDoesntRequireAnimations`), and copies whose emitter is busy: the ColAccel.cpp slots `5b32f0`, `5b33d0`,
`5b3450`, `5b3470` are FileLoader_overlay.cpp's `SetWetRoadReflection`, `SetDontCollideWithFlyer`, `SetIsAnimated` and
`SetIsDoor` by their place in its run (atomic flags before the time setters, clump flags after), but #152 had a release
at 03:22; `CRenPar::InterpolateAll` (6e52d0, 11 bytes off as WaterLevel.cpp's copy: one `movsx` scheduled early) waits
for #1890; fx.cpp's `4a1340`/`4a1360` are fxEmitter.cpp's `CMaths::SinTabel`/`CosTabel` taking radians as Android's
Maths.h does (PC's take table units), but #77 is busy and the change reaches sprite2d.cpp.

**Next:** `5b32e0` (a 16-bit store at +0x10 in FileLoader_overlay.cpp's run: `SetDynamicIndex`'s bytes, but on PC only
ObjectData.cpp calls it); `65b2f0` (`CTaskTimer` in TaskFlee.cpp's run); the ColAccel setters above when #152 is quiet;
`4dfb10`/`4dfb20` (CAEBankLoader's constructor and destructor by Android's order, but AEAudioHardwarePC.cpp's alias
calls 4dfb20 `CAEMP3BankLoader`'s destructor, and #113 is busy).
