# clang emits the type of every explicit cast, so an unreferenced pointer type in a libGTASA unit is a cast in that unit's code

Family: classes

**Symptom:** you think the original casts `this` (or another pointer) to a class that Android's text never names in that
file. The rows fit the cast's length, but a column alone doesn't show a type. Or a libGTASA unit's DWARF holds a
`DW_TAG_pointer_type` to a declaration-only class, and no variable, member, parameter or return type refers to it.

**Try:** read that pointer type as a cast. clang 5 writes a type DIE for the target type of every explicit cast in the
unit's code, even when no variable has that type. So a pointer type that nothing else in the unit refers to marks a cast
somewhere in the unit. That backs a cast form that Android's text lacks. fin2 (#3861) landed one in
`CPhysical::ProcessCollision` (54dfb0). The trailer arm now writes `((CTrailer *)this)->m_aWheelRatios[j] = 1.0f;`
(Physical.cpp:4612). The include `#include "../Vehicles/Trailer.h"` (Physical.cpp:32) is part of the same form, as the
member access needs the complete class and no header Physical.cpp reads includes it. Same bytes. The evidence is:

- **The rows.** In libGTASA the car arm's store is at Physical.cpp:1495:47, the bike arm's at 1500:41 and the trailer
  arm's at 1505:44 (fin2's result file numbers them 358, 363 and 368). That is 6 columns fewer for `CBike` than
  `CAutomobile`, and 3 fewer for `CTrailer`.
- **The type.** libGTASA's Physical.cpp unit (CU at 0x9d7474) has `DW_TAG_pointer_type` 0x9e2372, whose type is 0x9e2377
  `CTrailer` (`DW_AT_declaration`). No DIE in the unit refers to 0x9e2372. Get it with `llvm-dwarfdump --regex -n
  '.*Physical\.cpp$'` for the CU's offset, then `--debug-info=<offset> -c -r 100000`. The unit's other unreferenced
  pointer types, `CBike *`, `RwFrame *` and `const RwObject *`, are cast targets in our text or in RenderWare's macros.
- **The splice.** Android's text has no CTrailer at all. The r15c splice with the cast gives both the 1505:44 row and
  the unreferenced `CTrailer *` DIE.

Look for the cast on a line whose columns fit the class name's length. fin2's kit and splices are in
`~/.cache/gtasa-pc/fm/fin2/` (`v/`, `cc/`).

**What a cast type does and doesn't show (cst, #3879).** cst scanned all 732 libGTASA units: 978 type DIEs nothing
refers to, 836 of them pointer types. 364 units map to our files. The scanner and its splice kit are in
`~/.cache/gtasa-pc/fm/cst/` (`README.txt`; `kit/unref.py` lists a unit's unreferenced types, `kit/spl.py` splices an
edit into Android's file). Read the DIEs this way:

- **A reference cast leaves no DIE.** `(T &)x` is an lvalue cast and clang writes no type for it, so a missing `T &`
  says nothing. An unreferenced `T *` next to a reference cast of ours means the original cast a pointer there.
  `CCarEnterExit::IsPlayerToQuitCarEnter` now has `((CPlayerPed *)&ped)->GetPadFromPlayer()` (TaskCarUtils.cpp:617).
  The unit has an unreferenced `CPlayerPed *`, and row 1423:37 is the call's column for the pointer form with one tab
  (the reference form gives 35).
- **No `T *` in the unit at all rules out a pointer cast to T** in the code the unit emits, base classes included.
  player.cpp has no `CTaskComplexEnterCar *` at all, only const ones. Its three unreferenced types,
  `CTaskComplexEnterCarAsDriver *`, `CTaskComplexDragPedFromCar *` and `CTaskComplexEnterCarAsPassenger *`, are
  `CPlayerInfo::Process`'s three casts now (player.cpp:1369, 1375, 1394). TaskSecondary.cpp has no non-const
  `CEventEditableResponse *`, and its `CEventGunShotWhizzedBy *` (0x00fe2837) is unreferenced. So
  `CTaskSimpleDuck::MakeAbortable` casts to the derived class (TaskSecondary.cpp:1169), in the arm that tests
  EVENT_SHOT_FIRED_WHIZZED_BY.
- **Const and non-const casts leave different types.** TaskAttack.cpp has an unreferenced non-const
  `CEventGunAimedAt *` (0x00e372b4), so `CTaskComplexKillPedOnFootArmed::MakeAbortable` casts without const
  (TaskAttack.cpp:4796). EventHandler.cpp's `CEventChatPartner *` (0x007aa025) is the same case
  (`ComputeChatPartnerResponse`, EventHandler.cpp:564, where the local stays const as the DWARF has it).
- **A const cast to a type a local already has leaves nothing new (aud28, #3888).** The type is the local's DIE, now
  referenced. So the evidence for a const cast is that the non-const type is missing. EventHandler.cpp's only
  `CEventPedToFlee` pointer types are const: 0x007aa0d3 is the local `pEventPedToFlee`'s type (DWARF 4809), and
  0x007b0265 is the declaration's `this`. The function has concrete inlined instances, so a non-const cast would have
  left a `CEventPedToFlee *`. That's why `ComputePedToFleeResponse` keeps Android's
  `(const CEventPedToFlee *)pEvent` (EventHandler.cpp:619).
- **RenderWare pointer types aren't evidence.** `RwV3d *`, `RwRGBA *`, `RwFrame *` and `const RwObject *` come and
  go between libGTASA's RW headers and Android's RWMBR, which writes some macros as inlines. Most of the 430
  unreferenced types that our .cpp never casts to are RW types (188 are left after taking out the types some header
  casts to).

None of this changes PC's bytes. cl 13 gives the same code for a cast to the derived class that calls an inherited
non-virtual inline, and for a const or a non-const pointer cast. A cast's spelling also costs no symbol. A whole-file
try-func of all five units kept every function, the count-fragile TaskAttack.cpp and EventHandler.cpp included. So the
DIEs choose the form. The rows help where the type's name changes the length: Bike.cpp's
`((CBmx *)pVehicle)->m_nFixRightHand = 0;` (Bike.cpp:3298, with `#include "Bmx.h"`) fits the store's row, 5628:39 (the
`strbne` at 567a34), with two tabs, where the CBike form gives 40. cst's result file calls it 43:39, counted from
the function's first row (5585). Not every DIE had a site. cst's leads are in `~/.cache/gtasa-pc/fm/cst-result.txt`. cst2 (#3890) has since
landed PedIntelligence's `IsInACarOrEnteringOne` (the unit has no `CTaskComplexEnterCar *`, so both of the old casts
were contradicted), Vehicle.cpp's `KillPedsGettingInVehicle`, TaskTypes.cpp's `IsFleePedTask` and script11's
`CHeli *`. TaskGoTo.cpp's non-const event casts, PedGroup's two reference casts and AEPedAudioEntity's `CAutomobile *`
are still open. A cast of ours with no DIE in the unit (`FindPlayerTrain`'s `(CTrain *)`, cheat.cpp's
`(CBmx *)`) is a downcast the code needs, so it can't simply go.

**The spelling, the arms and the spacing (cst2, #3890).** cst2 added three rules:

- **A cast spelled through a typedef leaves a DIE named after the typedef.** The DIE is a pointer to the
  `DW_TAG_typedef`, not to the class. TaskGoTo.cpp's unit has an unreferenced `TTaskComplexSeekEntityFixedPos *`, and
  an r15c splice of `((TTaskComplexSeekEntityFixedPos *)p)->SetEntitySeekPosCalculator(...)` adds exactly that DIE.
  So `CTaskComplexInvestigateDisturbance::CreateNextSubTask` is written that way now (TaskGoTo.cpp:4574). The typedef
  is TaskSeekEntity.h:812 in the DWARF and TaskSeekEntity.h:220 in ours. A cast spelled with the template's arguments
  gets a DIE named after the instance instead, such as `CTaskComplexSeekEntity<CEntitySeekPosCalculatorStandard> *`.
  Either way the DIE's name pins the spelling. A scanner keyed on the bare template (`CTaskComplexSeekEntity<T> *`)
  never matches, so the missing DIEs for the Clone casts in script9/10, TaskGangs and TaskGoTo aren't evidence. A
  cast's spelling costs nothing, but a new typedef does: one symbol in each of the 16 units that include the header
  (PedGroup, EventHandler, TaskAttack and others). cst2 priced it with try-func and cwprobe.
- **Arms that clang tail-merges leave one inlined call but one DIE per cast.** `CPedIntelligence::IsInACarOrEnteringOne`
  (601cc0) has no `CTaskComplexEnterCar *`, only unreferenced `...AsDriver *` and `...AsPassenger *` DIEs. Its tests
  are at rows PedIntelligence.cpp:4892:6, 4897:6 and 4902:6, but `GetTargetVehicle` is inlined only once, at call line
  4894. clang merged the passenger arm's identical return into the driver arm's. So PC's form, one cast per arm
  (PedIntelligence.cpp:3322-3335), is the original's, and Android's one-site form doesn't fit the rows. In
  `CVehicle::KillPedsGettingInVehicle` (6d82f0) the second arm shows in two places. The test rows are Vehicle.cpp:2847:8
  and 2855:9, so the second `if (pTask)` is one tab deeper than the first. The second `FindTaskActiveByType` is inlined
  at call line 2854, and the AsPassenger local is at 2857, in a block of its own. So the AsDriver task gets its own
  `if (pTask) { CTaskComplexEnterCarAsDriver *pTaskEnterCar = ...; }` arm, and the passenger search sits in its `else`
  (Vehicle.cpp:1926-1940). Read a merged second arm off its `if`'s indentation and its call line, not off a second
  inlined call.
- **A constant store's row is at the column where the right-hand side starts**, so one column off from our spelling is
  the cast's spacing. In `ProcessCommands2000To2099`, SET_HELI_BLADES_FULL_SPEED stores 0.22f at row
  script11.cpp:3095:53 (the `movw` at 3371e0). `\t\t\t((CHeli*)pVehicle)->m_aWheelAngularVelocity[1] = 0.22f;` puts
  the constant at 53, `(CHeli *)` puts it at 54, and Android's type, `(CAutomobile*)`, puts it at 59. The plane
  arm's 3097:42 fits `(CPlane*)` the same way. That author wrote no space before the `*`. Ours keeps the file's
  `(CHeli *)` (script11.cpp:2444), as the column only settles the type. The same count tells const from non-const in
  `CUpsideDownCarCheck::IsCarUpsideDown`. Rows script.cpp:1544:58 and 1546:52 put each `nNoOfContactWheels` right
  after `((CAutomobile *)pVehicleToCheck)->` and `((CBike *)pVehicleToCheck)->` with two tabs, and the const forms
  would give 64 and 58. That agrees with the unit having no `const CAutomobile *` or `const CBike *` (script.cpp:255,
  256).

cst2's other landings follow the const rules above. `CTaskCategories::IsFleePedTask` initialises the DWARF's const
local (133) from a non-const cast. `CRunningScript::GivePedScriptedTask` casts to `const CEventScriptCommand *`, as
the unit has only an unreferenced const one. The rest of cst's two lists are header inline casts, mobile-only or
PC-only code, or template instances (`~/.cache/gtasa-pc/fm/cst2-result.txt`).

**A cast inside a comparison, a base-typed local, and template instances (lds18, #3904):**

- **A cast in a comparison shifts every column after it by the cast's length.** The columns before it don't move. In
  `CShotInfo::Update` (739e60), row ShotInfo.cpp:284 has `SprayResult`'s test at :12 and the `&&` (`cmp r0, #0x2`,
  5db64e) at :29. Both are 13 columns before ours, the same offset as the rest of the function. The
  `m_pEntShotOwner` load (5db6aa) is at :56 and the `FindPlayerPed` call (5db6ac) is at :75. At the same offset, the text
  without the cast puts them 13 columns earlier, and 13 is the length of `(CPlayerPed*)`. The unit has an unreferenced `CPlayerPed *` (0x0127cc4d). So the test is now
  `SprayResult == 2 && (CPlayerPed *)pShotInfo->m_pEntShotOwner == FindPlayerPed()` (ShotInfo.cpp:186), with the
  file's spacing. Same bytes. A shift that starts partway along a row and then stays the same is one token of that
  length. A shift that grows with each use is a respelled pointer
  ([11-20-2353](2026-11-20-2353-a-member-loads-column-shows-which-pointer-it-was-read-through.md)).
- **A local of the base type with a cast at each use.** `TASK_CHAR_SLIDE_TO_COORD_AND_PLAY_ANIM` in
  `CRunningScript::ProcessCommands2000To2099` (472310) has a DWARF `pTask` of type `CTask *` (2248). Its
  `new CTaskComplexSequence` is on 2250, a line apart from the declaration. The unit has an unreferenced
  `CTaskComplexSequence *` (0x00611386), and an r15c compile of Android's text doesn't make one. The three `AddTask`
  call columns (2251:36, 2255:45-49, 2259:49) fit `((CTaskComplexSequence *)pTask)->AddTask(` at two and three tabs.
  So the code is now `CTask *pTask;`, then `pTask = new CTaskComplexSequence;`, then the cast at each of the three
  `AddTask` calls (script11.cpp:2110-2113 on). Same bytes.
- **A template's cast leaves its DIE in every unit that instantiates it.** cst2 found unreferenced
  `CTaskComplexSequence *` DIEs with no site in TaskGangs, TaskPolice, TaskSeekEntity and savegame_overlay. Each of
  those units instantiates `CTaskComplexSeekEntity<T>::CreateSubTask`, whose sequence arm casts
  `(CTaskComplexSequence *)` (lds18's `cumap`). So before looking for a site in a unit's own code, check whether a
  template instance there explains the DIE. libGTASA has no DIE for Android's typedef `TSequence *`, so the original
  wrote the class name, as our copies do. TaskPolice's unreferenced `CTaskComplexOpenPassengerDoor *` and
  `TTaskComplexSeekEntityStandard *` were already casts of ours (TaskPolice.cpp:1738, 1767, 1772, 1811). cst's scan
  key missed them. Still open: script.cpp's `CBoat *` and `CTrailer *` (the arms are
  tail-merged, and no trailer site fits) and InteriorManager's `CBuilding *`.
