# An inlined constructor's call line shows how a constructor was written: decl+0 is an implicit base, a list line an explicit one, and a same-class Init at decl+2 a body of `Init();`

Family: classes

**Symptom:** a constructor's exact r15c splice is byte-identical to libGTASA and its member stores sit on libGTASA's
lines, but the base constructor or a helper is inlined, so there's no `bl` row to place it. Or libGTASA's store rows
are on another function's lines (its `}` row comes before them), where Android's text sets the members directly.

**Try:** list the `DW_TAG_inlined_subroutine`s directly under the constructor and compare each one's
`DW_AT_call_line` with the constructor's `DW_AT_decl_line`, then pair our splice's rows with libGTASA's by code offset
and count lines from the decl line or the `{`, never from our list's first line (our signatures wrap). Each DIE and
row below was re-read:

- **An inlined base at decl+0 is implicit, and on a list line it was written.** `CEventSexyVehicle::CEventSexyVehicle`
  (4af010) is declared at 4319, inlines `CEvent::CEvent` at call line 4320, stores `m_pSexyVehicle` at 4321:3 and has
  its `{` row at 4322:1. Our implicit base put the call on the decl line. aud42 (#4047) wrote `: CEvent(),` there and
  in nine more Events.cpp constructors, which moved every splice's call line to decl+1 with the same ARM and cl 13
  bytes (Events.cpp:2655-2658). The control is `CEventCopCarBeingStolen` (4b1740): declared at 6671 with `CEvent` at
  6671, so it keeps its implicit base. aud41's out-of-line rule (#4032, in
  [the mem-initializer file](2026-11-24-0257-a-constructors-mem-initializer-stores-keep-the-lines-theyre-written-on-so-libgtasas-store-lines-give-the-lists-order-and-stores-above-the-brace-row-are-a-list.md))
  only read `bl` rows, so it couldn't see these.
- **Count from the decl line or the `{`.** `CTaskComplexSitDownThenIdleThenStandUp` (631460) is declared at 1670,
  with `blx CTaskComplex::CTaskComplex` at 1671:4, stores on 1672-1674 and `{` at 1675:1. Our signature takes two
  lines, so `: CTaskComplex(),` is on TaskBasic.cpp:898, four lines above our `{` at 902, as in libGTASA.
  `CTaskComplexEnterCar` (63a220) has its base call at 1801:3, decl+2 (TaskCar.cpp:70, after a three-line signature).
  aud41's scan wanted libGTASA's row at or below our first list line, and missed both.
- **Implicit member initialisers also go on the decl line.** `CTaskSimpleStandStill` (62f310) is declared at 82 with its
  implicit base call at 82:24, the constructor name's column, and `CTaskTimer::CTaskTimer` inlined at call line 82 too,
  its stores on TaskTimer.h:13. The members are stored on 83:3 to 86:3 and the `{` is at 87:1, so there's no list line
  for the `m_timer()` our text had. mil3 has since dropped it (TaskBasic.cpp:92-98). aud42 found 19 constructors that
  write `m_timer()` where every libGTASA `CTaskTimer` call is at decl+0, and 38 more Events.cpp constructors whose
  inlined base is at decl+1 while ours is implicit. Both are readable either way, so they're leads, not debt
  (`~/.cache/gtasa-pc/fm/aud42/leads-inl.txt`).
- **A same-class helper at decl+2 whose stores are on its own lines is a body of one call.**
  `CPlaceName::CPlaceName` (571f10) is declared at 30, inlines `CPlaceName::Init` at call line 32, has its store rows
  on Init's lines (user.cpp:39:11 and 40:8) and its `}` at 33:1. `CCurrentVehicle::CCurrentVehicle` (572030) is
  declared at 214, inlines `CCurrentVehicle::Init` at 216, stores at 221:18 and has its `}` at 217:1. mil2 (#4042) wrote
  both as `{ Init(); }` (user.cpp:102-105, 145-148), and the splice reproduces the `}` row four lines before the store.
  Android's direct stores aren't the original's text here. The other constructors whose libGTASA copy inlines a
  same-class helper (CFire, CDecision, CPedClothesDesc, `CMatrix(RwMatrix *)`, CWeapon and others) already call it on
  libGTASA's call line.

**A merged store sits on the first member's line, in declaration order.** In `CTaskComplexBeStill::CreateFirstSubTask`
(call line 294), the inlined `CTaskSimpleStandStill` stores `m_bForever` and `m_bTillStopped` with one `strh r3, [r0,
#0x18]` at 84:3, which is `m_bForever`'s line. The out-of-line copy stores them separately, `strb` at 84:3 and 85:3.
So an inlined instance shows where an entry with no row of its own was written: map each instance's store offsets to
members through the DWARF's member offsets (mil2's `inlprof.py`, `inlshow.py` and `layout.py` in
`~/.cache/gtasa-pc/fm/mil2/kit/`). mil2 saw one exception: a bit-field word's merged store took the last bit-field's
line. Leads: `CTaskComplexWander`'s two `CNodeAddress` entries are explicit at decl+5 and decl+6 (settled by mil3,
below), and `CTaskComplexKillPedOnFootArmed`'s two `CVector` entries are adjacent (decl+15/+16) where ours are at decl
+18 and +20.

**The column says it too, and the leads are settled (bse #4057, mil3 #4055).** bse spliced all 555 cl 13 constructors
that map to libGTASA, each whole definition word for word. For every base or member constructor call at depth 0 it
took the line relative to `DW_AT_decl_line`: an inlined call's `DW_AT_call_line`, or the row at an out-of-line `bl`.
clang puts an implicit initializer on the signature line at the column of the constructor's unqualified name. An
explicit one goes on its own list line. A list written on the signature line puts the call at the column after `) : `.
cl 13 gave the same bytes for explicit and implicit in all 147 constructors bse changed. Each row below was re-read:

- **Implicit: the name's column on the decl line.** `CTaskComplexLeaveCar` (63b8c0) is declared at 4731 and
  calls `CTaskComplex::CTaskComplex` at 4731:23, where `CTaskComplexLeaveCar::` ends. bse dropped our explicit
  base there and in six more (TaskCar.cpp:2040). `CTaskComplexUseMobilePhone` (6348a0) calls its base at 5914:29, its
  decl line and name column, and inlines `CTaskTimer::CTaskTimer` at call line 5914 too (TaskBasic.cpp:2677). `CPed`
  computes `this + 0x4ec` for `m_acquaintances` at 207:7, again its decl line and name column, so mil3 dropped our
  explicit `m_acquaintances()` (Ped.cpp:4264-4270).
- **Explicit: a list line.** `CEventInAir` (4b0cb0) is declared at 5872 and inlines `CEvent::CEvent` at 5873, so it's
  `: CEvent()` (Events.cpp:3458-3461). 133 constructors gained an explicit first entry this way: all 38 of aud42's
  Events.cpp leads, 94 Task constructors whose base `bl` is on a list line, and SlideToCoord. In 18 of them libGTASA's
  own signature wraps, so count from the decl line or the `{`, as above.
- **A list on the signature line: the column after `) : `.** `CCopPed` (5ddc60) calls `CPed::CPed` at 87:38,
  its decl line, which is `CCopPed::CCopPed(eCopType CopType) : CPed(PEDTYPE_COP)` (CopPed.cpp:19). `CHeli` calls
  `CAutomobile::CAutomobile` at 68:50 (decl 68), which fits `CHeli::CHeli(int nModelIndex, UInt8 CreatedBy) :
  CAutomobile(...)` (Heli.cpp:63). bse moved seven lists onto the signature line, with the splices on these columns.
- **mil3's member entries.** An explicit `m_member()` whose type has a constructor puts the inlined call on its own
  list line, and an implicit one on the decl line. `CTaskComplexWander` (66f450, decl 3000) has its base at 3001:3 and
  inlines `CNodeAddress::CNodeAddress` at 3005 and 3006, list lines, so `m_LastNode(), m_NextNode()` are now written
  (TaskGoTo.cpp:1997-1998; our signature takes one more line). mil3 dropped `m_timer()` from StandStill and eight more
  constructors whose `CTaskTimer` call is at the decl line. In `CTaskComplexFleePoint`, FleeEntity, the two SmartFlee
  constructors and `CTaskComplexWalkRoundObject` the call line says implicit too, but dropping the entry moves the
  rowed entries above it off libGTASA's lines, so libGTASA's list has a line there that something else fills. They keep
  `m_timer()` (TaskFlee.cpp:47). Drop an entry only where the rows agree with the call line.

`GangFollower`'s base call is on the decl line at column 31, where its name starts at 27, which nobody has explained.
`CTaskComplexKillPedOnFootArmed`'s two `CVector` calls, RunNamedAnim's `m_offsetAtEnd` and the others are leads in
`~/.cache/gtasa-pc/fm/bse-result.txt`. bse's scanner is `fm/bse/bscan.py` (README.txt). These are readable forms, so
under the 2026-11-24 ruling they're ways to read the original, not tags.
