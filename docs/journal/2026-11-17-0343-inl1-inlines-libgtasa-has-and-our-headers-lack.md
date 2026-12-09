# 2026-11-17: inl1, the inlines libGTASA has and our headers lack

**Done.** An inventory of every `DW_TAG_inlined_subroutine` in libGTASA whose abstract origin is declared in a game
header (`Code/...*.h`, mobile folders `Android/` and `AndNSight/` left out): 3,180 inlines, 62,171 call sites. Each was
looked up in our `src/**/*.h` by class and member name (overloads not told apart), and each call site's enclosing
function matched by name against `config/matched` (matching or dual). #2815 and #2842 had already done the getters our
headers declare, so this is about the rest.

| kind | inlines | call sites | sites in PC-matched functions |
| --- | --- | --- | --- |
| declared with a body in our headers | 2289 | 54559 | 50188 |
| declared, no body (defined in the .cpp that uses it, e.g. `CEntity::GetBoundRadius`) | 90 | 1040 | 606 |
| name declared elsewhere (another class, or a template form) | 149 | 2548 | 447 |
| implicit (DW_AT_artificial: copy assignments, implicit ctors/dtors) | 82 | 138 | 90 |
| missing | 203 | 1117 | 110 |
| mobile-only class or header (touch, widgets, SArray, OAL, endian, RQ) | 367 | 2769 | 1013 |

Top missing by call count: `CRect::Width()` 138 (38 CUs), `CRect::GetCenter() const` 135, `CRect::Height()` 129, then
RWMBR's texdb/gl2toes2 helpers and specialfx.h's four global initialisers. Missing by header: Maths/rect.h 3 inlines
and 402 sites, RWMBR/SDK/src/texdb/batexdb.h 67 and 240, Renderer/specialfx.h 4 and 188, Task/TaskBasic.h 33 and 33,
Task/TaskAnims.h 23 and 26 (no PC-matched sites in those last two). The "name elsewhere" group with PC sites is
nearly all GenericGameStorage.h's `LoadDataFromWorkBuffer<T>`/`SaveDataToWorkBuffer<T>` templates (about 500 sites),
which are mobile's endian wrappers: PC's call sites pass a pointer and a size.

**Each missing inline's sites in PC-matched code, checked against our text and Android's:**

- Mobile-only work at the site, so PC has nothing to replace: `CRect::Width/Height/GetCenter` (every site reads a touch
  widget's screen rect: the radar transforms, hud, darkel, the loading screen), `CLoadingScreen::Pump`,
  `CGenericGameStorage::Set/GetStorageFailed` and `GetCurrentSlotVersionNumber`, `CVehicle::GetTappedGasTankVehicle`,
  `CBaseModelInfo::GetModelName` (HandObject, SavePedPool), `CAEStreamingChannel::GetActiveTrackHeader` /
  `IsSmallStream` / `GetDataSize`, `FxSystem_c::GetBoneEntity` / `ClearParentMat` (RemoveThisPed's script-effect
  loop), `CTxdStore::SetTxd`, `CPed::GetMagnetizeTarget`, `GetDriverViewMult`, `IsWideAspect`,
  `CMenuManager::GetCurrentScreen`, `RQHasCap`, `GetEndianBitfield`, `RwStreamReadUInt32`.
- `CEntity::SetHasHitWall(bool)`: ours was a CPhysical member (Physical.h). libGTASA's is CEntity's, at Entity.h:124
  next to `GetHasHitWall`, as Android's text. **Moved** to Entity.h, before `GetHasHitWall`; the accepted copy (542040)
  is now `?SetHasHitWall@CEntity@@QAEX_N@Z`. Its eight sites already called it. Full build matches.
- `CPad::ShockButtonLJustDown()`: ours was `LeftShockJustDown`, a name of ours (line-diff-prelude.h mapped it to
  libGTASA's). **Renamed**; the accepted copy (509840) and the alias row follow, and the prelude line is gone. Full
  build matches: a rename doesn't move symbol numbers.
- `CPad::GetFunctionKeyJustDown(int)` (EditCodesForControls) and `CPad::EnableControlsCamera()` /
  `DisableControlsCamera()` (CamControl, where Camera.cpp has file-local static helpers of ours): the getter forms
  give exact bytes in their functions, but every Pad.h placement tried flips Camera.cpp's 519810 and one or two of
  52f110, 55a210, 5bccd0. **Backed out**; the table is in symptom 2026-11-17-0343, for dec9's Camera.cpp windows.
- `CPad::GetKeyJustDown(char)` in EditCodesForControls's first loop (declared already, libGTASA inlines it at 4469):
  `GetPad(0)->GetKeyJustDown(C)` makes the function 0x5ee bytes for the original's 0x5d0 (the char parameter's
  `(uint8)` keeps the loop from being strength-reduced), so the direct reads stay.

**No tags removed:** none of the sites carried one.

**Next.** The Pad.h items above are blocked only by the count windows (519810 in every case). The `nobody` group
(606 PC sites) is declared already and was left alone. The texdb/gl2toes2 and specialfx.h groups have no PC-matched
sites.
