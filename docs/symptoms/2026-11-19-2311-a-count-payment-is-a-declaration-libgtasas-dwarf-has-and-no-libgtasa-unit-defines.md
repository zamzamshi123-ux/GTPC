# A count payment is a declaration libGTASA's DWARF has and no libGTASA unit defines

Family: locals

**Symptom:** a real header move (an enum the DWARF puts in a header, in place of a .cpp's copy) breaks a count-fragile
function, and the maintainer's ruling (#3296, on #3495) leaves no pad or new status to absorb it: a move is paid with
real declarations, checked with `tools/count-windows.py`, or stays blocked.

**Try:** pay with declarations the original had and that cost no code: libGTASA's DWARF declares them, no unit of
libGTASA defines them (Android's `defsites.py`; run it from a scratch directory, as it writes `build/.cache` under the
working directory), and this build has no storage or code for them. pay (#3507) landed MIRROR_FLAGS_* (zonecull.h,
+9), CActiveSkidmark's states (+4), BIG_MESSAGE_5..7 (+3), eAudioOutputModes and SWIRLS_* in Frontend.h (+10) and paid
with CMBlur's seven in mblur.h (+20, read by Camera.cpp only), 15 of Android's body-less CPad declarations in Pad.h
(+17) and two in Renderer.h (+2); full build matching:

```cpp
// BlurOn, ms_bJustInitialised, pBufVertCount, Initialise, AddRenderFx, CheckWithinHudArea and PosInside are declared as
// libGTASA's DWARF and Android's mblur.h have them (mblur.h:92, 94, 95, 84, 88, 101, 102). No unit of libGTASA defines
// the four functions, and this build has no storage or code for any of them; they pay for the count-fragile units'
// header moves (#3499)
class CMBlur
{
public:
    static bool BlurOn;
    static float Drunkness;
    static bool ms_bJustInitialised;
    static int32 pBufVertCount;
```

- Check a candidate isn't a PC function under another name: Android's `CWeaponEffects::ClearAllCrosshairs` is PC's
  `ClearCrossHairsImmediately` (same body), so declaring it would add a second member for one function.
- Re-run `count-windows.py --reads` after every merge: once #3502 made Vehicle.h include VehicleModelInfo.h, PedGroup.cpp
  read the light enum's header, which a `--reads` run from before the merge didn't list. il-dump of the unit's key
  symbol (PedGroup's `??0CTaskComplexSequence@@QAE@XZ`) confirms it.
- Measure at the header's own place: Camera.cpp's four functions follow additions ahead of TheText and between TheText
  and gHandShaker separately (on 6efb0b487 every byte held only with the two summing to 64, the later at 9 to 17, or
  the earlier at 47 to 50 with the later at 9 to 12), and 51b850 follows a symbol ahead of mblur.h (Camera.cpp's
  line 12), so its top-of-file map (+2..+7) was wrong for header additions (+1..+24 all failed). One pad file serves
  every place and count: `#define PAY_N X` and `#include` of an absolute `padn.h` behind an `#ifdef`, its lines
  `#if PAY_N >= i` / `extern int payPadi;` / `#endif`, with `/DX=N` on the command line.

Left blocked (#3499): AE_SOUND_*, the vehicle light enum, Events.h's queue limits and GROUP_COMMAND_*, all on PedGroup's
5f8180, which has -3..+2 of room ahead of TaskBasic.h and would need +51..+62 more there, against about 23 real
PedGroup-reaching declarations left. The fleet's pay (#3502) paid the other way, removing declarations neither Android
nor the DWARF has; either moves every unit, so whichever lands second re-chooses. Costs and windows are in
[11-19-1947](2026-11-19-1947-the-count-is-c1xxs-symbol-serial-a-pch-keeps-it-and-androids-headers-cant-give-the-originals.md)
and [11-19-1828](2026-11-19-1828-a-header-only-some-fragile-units-read-pays-them-apart-and-a-unit-can-follow-only-what-precedes-one-include.md).

Copy the whole DWARF signature, return type (`DW_AT_type`) included, not only the name and parameters. #3685 declared
`CPostEffects::GetZBufferRasterInfo` as `static void ...(int32 &)`; libGTASA's DWARF (PostEffects.h:457) and Android's
PostEffects.h (:77) return `uint32`. aud15 (#3695) fixed it (PostEffects.h:224); cwpredict gave ALL KEEP with no key
moving. The build was the same both ways, so a wrong return type shows up only against the DWARF.

**Removing an unbacked declaration pays too (cam3, #3832).** A header declaration that neither Android's header nor
libGTASA's DWARF has, of a function defined before every use or never used, can go. It pays as a negative cost. cam3
landed blk2's four count-blocked items, all DWARF-backed: Frontend.h's gallery members for `_pad09` (+4) and
`ChangeLanguage(int8)` (+2), autopilot.h's `ConstrainAreaMin/MaxX/Y` for `_pad52` (+3), and Vector2D.h's `operator!=`
(+4, in the PCH). It paid for them with Placeable.h's two `TransformVector` declarations (-7; Placeable.cpp defines both
before any use, as Android's does), Camera.h's `CameraObscuredByWaterLevel` (-1) and handy.h's
`SetFilterModeOnClumpsTextures` (-3) and `SkinSetBonePositions` (-2). The net was 0 for Camera's 51a740 and
LoadHandlingData's 5bd830. handy.h still has more unused unbacked ones (`ObrsPrintfString` 4, which dod spent in
#3850, `RpClumpConvertGeometryToTL/TS` 2+2, `SkinGetBonePositions` 2). They are kept for whoever pays Init_overlay, as only
Camera.cpp and Init_overlay.cpp read handy.h ahead of a key. A declaration that only one other file uses (Object.h's
`IsObjectPointerValid`, VehicleModelInfo.h's `AddVehicleRemapTxd`) can't go without an equally unbacked prototype in
that file.

**What counts as DWARF-only (pay14, #3833).** A member declaration DIE with no libGTASA symbol behind it (check with
`nm -C`) that isn't in PC's `functions.csv` is a backed payment: a member the original declared and never defined. A
member libGTASA *defines* that PC lacks is mobile's addition, not a payment: `COnscreenTimer::Save/Load` (onsctime.h)
and `CScripted2dEffects::Save/Load` (2dEffect.h) belong to mobile's save system. So are mobile-pipeline declarations
(CustomBuildingRenderer.h). pay14 replaced Init_overlay.cpp's five unbacked forward declarations (-6,
[11-22-1800](2026-11-22-1800-a-free-functions-forward-declaration-leaves-nothing-in-libgtasa-so-only-a-call-ahead-of-its-definition-shows-one-existed.md))
with four DWARF-only members, net 0: `static Int32 NumFreeCoronas();` (Coronas.h:132, DWARF :142, +1),
`DebugDrawInternalCamTexture()` and the private `DrawPlate(char *)` (CustomCarPlateMgr.h:46/49, DWARF :80/:84, +3; a
DWARF member with no accessibility attribute in a `class` is private), and `RenderEntityInGlass(CEntity *)` (glass.h:54,
DWARF :116, +2). Spares priced and left: cranes.h's six (DWARF :99-115) and cargen.h's four, 1-3 symbols each, both
read by carctrl too. LoadHandlingData (5bd830) keeps at 0..+48 and at an isolated +50 (that is, -14), and nowhere else.

**Where every window allows, they go in for their own sake, and a header the PCH or a 0..0 unit reads takes none (dod,
#3850).** dod listed each game-header class's member declaration DIEs in libGTASA's DWARF
(`~/.cache/gtasa-pc/enum/dod/bin/classdecls.py`, `miss.py`, `plan.py`) and kept those with no libGTASA symbol and no PC
function. The classes our headers define lack 251 of them (1,574 more belong to classes we don't define). dod landed 99
in 32 headers, in the DWARF's `decl_line` order with its accessibility and the DWARF line in a comment, taking
parameter names only from the same class in Android's header (Route.h's `Insert`/`SetSize`/`Remove`, carctrl.h's
`RemoveDistantCarsSectorList`, AEAudioHardware.h's private `InitialiseReverb`, and so on). It excluded 49: mobile pipeline
and network (`CMsg*`) APIs, copy constructors and `operator=` (they replace the implicit ones), `CMatrixSerialize`, and
overloads ours already has. Boat.h's two (+2) and Heli.h's one (+1) in Camera were paid with handy.h's unused
`ObrsPrintfString` (-4), same bytes. 103 stay leads, and most are blocked by where they are, not by what they cost: a
header that ControllerConfig.cpp reads ahead of 52fe10's key (room 0..0), or the precompiled header, which every unit
reads first, moves a fragile function by any non-zero amount, so a declaration there needs a backed removal in the
same stream to pay it. 18 of the leads are in PCH headers (matrix.h, Rect.h, TxdStore.h, tag.h, loadingscreen.h,
PC_PlantsMgr.h, AnimBlendAssocGroup.h). cnm's `NUM_BIG_MESSAGE_ROWS` (#3858) is the same case for an enumerator:
messages.h, +1 for 52fe10, blocked. Others need a type the header can't see (`CSector`, `SArray`, `ePedType`, a
`CLinkList<...>` parameter), and garages.h's `FindDoorsEntitiesSectorList(CPtrList &, bool)` broke VC10's compile
([11-23-0047](2026-11-23-0047-try-func-alls-vc10-side-compiles-without-the-precompiled-header-so-a-header-must-declare-every-parameter-type-it-uses-itself.md)).
The full table is `~/.cache/gtasa-pc/enum/dod-result.txt`. Of the 49 exclusions, 18 are these PCH and template
leads, counted again among the 103 (aud27).

"Nothing points back" has to include inline definitions (aud27). Two of dod's 99, `FxSystem_c::GetBoneEntity` and
`ClearParentMat` (FxSystem.h:371/372), have no symbol and no concrete definition. But an abstract DIE (`DW_AT_inline`)
names each declaration DIE by `DW_AT_specification`, and script5.cpp:6899/6900 inlines both. Android's fxSystem.h
gives them bodies, and their only user is mobile's loop over `ScriptEffectSystemArray` in `RemoveThisPed`, which PC
lacks. So they are mobile additions, and aud27 took them out of fxSystem.h again (-2, PedGroup only). Collect every
`DW_AT_specification` and `DW_AT_abstract_origin` target in the dump before calling a declaration DWARF-only. Rooms after #3850 (rsw8's cwprobe): Camera -10..+2,
PedGroup -5..+0, Stats -5..+0, ControllerConfig 0..0, carctrl -7..+27, Init_overlay -1..+32, EventHandler -31..+1.

**Search over groups of declarations, not one at a time, as a hole can only be jumped by a group (dod2, #3862).** A
function's keep set can have holes. EventHandler's 4c2610 keeps at +0 and breaks at +2..+10, so Route.h's four
CNodeRoute members (+8) alone break it. With TaskBasic.h's two `CountTasks` as well, +17 in all, it keeps. A search that adds
one item at a time and stops at the first break never gets there. dod2 grouped the items by which keys they move (their
signature) and searched the groups' achievable sums with branch and bound, against cwpredict's verdict logic for each
subset (`~/.cache/gtasa-pc/enum/dod2/bin/`: `items.py` prices each item, `common.py` makes the groups, `bnb.py` searches
them and `apply.py` writes the subset in dod's comment format). It landed 22 of dod's count-blocked declarations and
cnm's `NUM_BIG_MESSAGE_ROWS` (messages.h, messages.cpp, hud.cpp). Among them are Route.h's four, TaskBasic.h's two (with
`template <class T> class SArray;`), carctrl.h's `RemoveDistantCarsSector(CSector &)` (with `class CSector;`, Android
carctrl.h:14), garages.h's `FindDoorsEntitiesSectorList` (with `class CPtrList;`, Android garages.h:12, which fixes dod's
VC10 failure), Frontend.h's two, TaskSecondary.h's four, DummyPed.h's `SetPedType`/`GetPedType` (with Android's
`#include "PedType.h"`) and six free constructor declarations
([11-22-1158](2026-11-22-1158-what-each-declaration-costs-in-symbol-numbers-measured-so-cwpredict-counts-classes-enumerators-and-redeclarations-right.md)).
It paid with handy.h's four unbacked declarations, `RpClumpConvertGeometryToTL`/`TS`, `SkinGetBonePositions` and
`SkinGetBonePositionsToTable` (-9 in Camera's stream). Android's handy.h has none of them. handy.cpp defines the first
three before any use, and RpAnimBlendClump.cpp declares the fourth itself (Android RpAnimBlendClump.cpp:17). So handy.h's
spares are spent. Rooms after #3862: Camera -11..+0, PedGroup -5..+0, Stats -5..+0, ControllerConfig 0..+12, carctrl
-13..+22, shopping -31..+0, Init_overlay -1..+32, EventHandler -5..+32, train -4..+32, TaskPolice -31..+6,
AEPoliceScanner 0..+7 and StencilShadows -17..+7.

Still blocked after dod2:

- **The PCH headers and PedGroup's TaskBasic.h, VisibilityPlugins.h and TaskAttack.h items.** PedGroup keeps only
  -5..+0, so it needs +59..+64. Only a PCH total of about 35 gets there, and at that total AEPoliceScanner's 4e6f60 and
  Camera's 51b850 split into UNKNOWN orders. The next step is a try-func of AEPoliceScannerAudioEntity.cpp, Camera.cpp
  and carctrl.cpp at that combination.
- **Camera-only items** (TaskCar.h's nine CreateTask, TaskGangs.h and TaskJumpFall.h's eight, TaskAnims.h's one,
  Collision.h's ProcessSphereSphere). Camera's 51a740 is at the top of its window, +2, and no backed counterweight is
  left in its stream.
- **About 40 declarations in headers Stats.cpp reads late**, which are UNKNOWN for its 55a780
  ([11-21-0444](2026-11-21-0444-a-diffs-count-cost-per-fragile-unit-is-predicted-from-one-logging-compile-per-unit-and-a-64-shift-map.md)).

**PedGroup's +59..+64 was a full round trip, without the PCH (dod3, #3883).** dod3 landed the first two of those
blocked groups, and #3791's `ABORT_PRIORITY_*`, as one combination of 78 items with no filler. They are 77 DWARF-only
member declarations, from the Stats-read headers, TaskBasic.h's 20 `CreateTask`, TaskAttack.h's six,
VisibilityPlugins.h's one and Camera's task headers (TaskCar.h's nine, TaskGangs.h's two, TaskJumpFall.h's five,
TaskAnims.h's one). The 78th is Task.h's three `#define`s, now the anonymous enum in CTask (Task.h:13-18). libGTASA's
DWARF has that enum in every CTask DIE with children (Task.h:195), and Android's Task.h:15 writes it. The 24 uses
outside CTask's subclasses take Android's `CTask::` qualification. A shift of exactly 64 on every key of a function
gives the same release order (keys sort by their value mod 64), so it keeps like 0. PedGroup's 5f8180 moved +62, inside
its -5..+0 room, with the non-PCH groups that reach it at their maximum. Camera's 51a740 and 51b120 moved exactly +64.
Where a function's keys moved apart, a fixed +64 says nothing, and each split was measured instead
([11-21-0444](2026-11-21-0444-a-diffs-count-cost-per-fragile-unit-is-predicted-from-one-logging-compile-per-unit-and-a-64-shift-map.md)):
51b850's own keys went +64 with its PCH key still, and 518500's three went (64, 59, 4). Both keep. The PCH headers
weren't needed, which kept 4e6f60's, 710d50's and 51b850's PCH keys where they were. The PCH items are still blocked:
any of them adds to both Camera (now at exactly +64) and PedGroup (+62), with no room left. So are Camera-side
Collision.h's `ProcessSphereSphere`, door.h's `Init`/`Process`, Pad.h's `SetLeftAndRightInverted` and TaskJumpFall.h's
`CTaskSimpleLand::CreateTask`. Rooms after #3883: Camera -11..+0, PedGroup -1..+4, Stats 0..+1, ControllerConfig -1..+1,
carctrl -8..+32, gangwars -31..+0 (no upward room now), shopping -31..+16, Init_overlay -2..+32, EventHandler
-18..+32, train -16..+32, TaskPolice -22..+32, TaskAttack -30..+31, AEPoliceScanner 0..+7, StencilShadows -17..+7,
AEPedSpeech -31..+14, SurfaceTable -31..+16 (aud28's cwprobe on 31935e787 agrees, with StencilShadows -31..+6).
Everything dod3 searched and measured is in `~/.cache/gtasa-pc/enum/dod3/` (`bin/gsearch3.py`, `bin/meas.py`,
`../dod3-result.txt`).

dod3 checked its items, and dod2's 22, against aud27's inline rule above. `CLoadingScreen::Pump` was a lead until then.
libGTASA has three inline abstract DIEs (0x0015139d, 0x0099dd55, 0x00bba1b3) whose `DW_AT_specification` names a
`Pump` declaration (LoadingScreen.h:53), so it's an inline definition, not a DWARF-only declaration. No DIE points at
any of dod2's 22.

**A DWARF-only declaration can be spent again for a backed move (ordy, #4106).** Defining
`CPlaceable::SetOrientation(float, float, float)` after the class, where libGTASA's DWARF has it, cost +4 in every
Placeable.h reader, and carctrl, ControllerConfig and Stats needed exactly -4. #4106 removed two of dod3's DWARF-only
declarations, `CSimpleTransform::SetTranslate(const CVector &)` and `CPlaceable::SetOrientation(const CVector &)`, 2
each. aud55 checked that no specification or abstract-origin DIE points at either. Both are backed, but they do
nothing except count, while the definition's place freed 11 functions. ordy flagged the trade as the maintainer's call,
and he merged it. Comments at both places say what was left out and why (Placeable.h:32-34, 94-96)
([11-24-2250 (cost)](2026-11-24-2250-moving-an-in-class-inline-body-after-its-class-costs-one-symbol-plus-one-per-parameter-in-every-reader-and-can-make-a-unit-that-relied-on-its-il-start-waiting.md)).
