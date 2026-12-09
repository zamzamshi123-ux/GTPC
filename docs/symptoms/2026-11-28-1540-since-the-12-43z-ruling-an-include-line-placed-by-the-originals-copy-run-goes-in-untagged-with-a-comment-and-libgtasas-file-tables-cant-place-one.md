# Since the 12:43Z ruling, an include line placed by the original's copy run goes in untagged with a comment, and libGTASA's file tables can't place one

Family: calls

**Symptom:** a header's inline copies come out ahead of or behind another header's in one object, against the
original's run, and the include order that fixes it has no text behind it: Android's list differs or has no such line,
and only the original's copies say where the header was parsed
([11-27-0958](2026-11-27-0958-libgtasa-records-no-include-order-so-the-originals-copy-order-is-the-evidence-a-header-pair-wrong-in-every-unit-is-an-include-inside-a-header-and-in-one-unit-a-cpp-include.md)).
Until 2026-11-28 these "copies-only" lines waited on the maintainer (sum11's item B3, #3296
[7239216057](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7239216057)).

**Try:** the maintainer's ruling of 12:43Z (#3750
[7239428035](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7239428035), with own17's #4324)
accepts them: an order fitted to the original's layout and an include line placed by it go in **untagged**, with a
comment saying the original's layout places them. A function held in place by an invented construct (#4324's dead
`if (0)` call) is still a FAKEMATCH, under its own issue (#4323). Landed since:

- **TaskGangs.cpp** (inc5, #4325): Ped.h, TaskGoTo.h and Events.h ahead of TaskGangs.h, though Android has TaskGangs.h
  first (src/Game/Task/TaskGangs.cpp:1-8). The original runs CPhysical::ApplyTurnForce (65da70), GetTargetRadius
  (65dae0), Events.h's bodies (65daf0-65de20) and then SetHadEnough (65de30). aud130 needed all three lines: Events.h
  alone holds 12 own functions, and without Ped.h or TaskGoTo.h GetTargetRadius is out of place.
- **TaskEmergencyServices.cpp** (inc5): TaskCar.h ahead of TaskAnims.h, for SetTarget (658680) ahead of
  CTaskSimpleAbseil() (6586a0), at src/Game/Task/TaskEmergencyServices.cpp:6. Android's file has TaskCar.h at :4, but
  aud130 found it backs only "ahead of TaskAttack.h". Android's own order (TaskBasic.h, TaskGoTo.h, TaskCar.h) leaves
  SetTarget out, as PC's TaskGoTo.h includes TaskAnims.h. The exact place is the copies'.
- **gamelogic.cpp** (inc6, #4333): Weapon.h and clothes.h ahead of Ped.h (src/Game/Control/gamelogic.cpp:50-56), for
  ~CWeapon and SetFirstPersonWeaponMode (4411a0, 4411b0), then CPedClothesDesc::GetModel (4411c0), then
  GetIsStanding (4411d0). clothes.h alone leaves GetModel out.
- **script12.cpp** (inc6): Object.h and a new door.h line ahead of Events.h (src/Game/Control/script12.cpp:37-42), for
  SetObjectScale (4745e0), RetDoorAngle (4745f0) and CPedModelInfo::GetFlag (474600). The file calls RetDoorAngle
  itself (:1841), so door.h isn't a header it doesn't use. script12.obj goes 6 → 5 copies out, and door.h alone leaves it
  at 6.
- **TaskBasic.h** (inc6): PlayerPed.h after Ped.h (src/Game/Task/TaskBasic.h:14-17), for CTaskTimer::Stop (62ebc0),
  CollectBusFare (62ebe0) and GetBus (62ebf0). Android's TaskBasic.h brings PlayerPed.h at the same point through its
  Events.h. The other 48 readers' sections are identical. Only TaskGoTo.obj's and Population.obj's COMDAT order changed,
  for copies the original keeps in neither.

seq3 went 300 → 296 (#4325) and 290 → 287 (#4333), with own 15 and 13 unchanged, every 64-shift cwprobe map identical
and every data section the same. A line next to these isn't always the same kind:

- **A line where the header was already parsed isn't a payment.** inc5's script9.cpp moves AtomicModelInfo.h after
  TaskSeekEntity.h (for 492f70/80), and Camera.h takes AtomicModelInfo.h's old line (src/Game/Control/script9.cpp:10-13).
  aud130 found that's where Camera.h was parsed before, through AtomicModelInfo.h → BaseModelInfo.h:5. It has to be
  ahead of TaskAnims.h too, or 493900, 493960 and 493e30 are held.
- **A line that only supplies IL isn't copies-only.** pickups.cpp's Pad.h (inc5) would give IL room ahead of
  a precompiled GetTranslate, but the original's pickups.obj has no Pad.h copy. That's steering, and wasn't landed.
  gng's Ped.h lines in Gangs.cpp and ClothesBuilder.cpp (#4332) are the same kind, and the user's ruling tags them
  FAKEMATCH under #4331
  ([gng's journal](../journal/2026-11-28-1610-gng-streaming-h-after-entryexits-h-with-gangs-cpp-and-clothesbuilder-cpp-ped-h-as-fakematch.md)).
- **A line inside a widely read header needs a payment check.** inc6's pathfind.h line in Ped.h fixes TaskGoTo's
  GetCoors (667310) but changes ControllerConfig's 52fe10 (room -0..+12), and script.cpp's Pad.h needs a line in
  Camera.h, BaseModelInfo.h or Entity.h, which Android's don't have. Neither landed.

**libGTASA's file tables don't decide include lines.** aud130 checked the DWARF CU file tables (`fm/sel/lib.line`):
each unit's table lists files in the order the unit first references them, not include order, so it gives no
evidence for a line's place either way. gng found the same for Gangs.cpp, whose table lists only the headers whose
types are referenced
([gng's #4327 journal](../journal/2026-11-28-1420-gng-the-streaming-h-contradiction-is-gangs-cpps-and-clothesbuilder-cpps-own-il-and-what-would-back-it.md)).
