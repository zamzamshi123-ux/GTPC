# libGTASA's definition order gives Wanted's whole emission run pass by pass, the original's CPool templates are in streaming's unit-end batch, and one function stays unexplained

Family: tools

**Symptom:** a unit's functions come out of cl 13 in passes (each pass emits what no longer waits on anything), and
one function seems to be in the original's first pass where our model says it must wait. Wanted's
WorkOutPolicePresence (main's Wanted.cpp:34) was read that way by hlb
([11-27-0130](2026-11-27-0130-before-calling-a-function-held-in-the-original-try-plain-forms-that-reach-what-libgtasa-inlined-there-or-a-late-header-helper-and-take-own-inline-from-pcs-cpp-not-dw-at-inline.md)):
a counterexample to CVector::Magnitude's game-wide hold, perhaps because the original's PCH instantiated CPool's
template members.

**Try:** read the passes in libGTASA's definition order before calling a function a counterexample. w7 (round 8,
2026-11-27, no PR; zsrv's scratch `fm/w7/kit`: reord.py re-sorts a .cpp's definitions by libGTASA's decl_line) found
that hlb's reading assumed main's order (ord2, #4017), which has no forward calls. With libGTASA's (line numbers
libGTASA's Wanted.cpp's), cl 13's rules give the original's whole run:

- **pass 1** (waits on nothing): InitialiseStaticVariables 94, UpdateWantedLevel 286, SetMaximumWantedLevel 534, the
  four Are...Required 581-593, NumOfHelisRequired 597, ResetPolicePursuit 615, ClearQdCrimes 696, AddCrimeToQ 711,
  ReportCrimeNow 784, the static RemovePursuitCop 1200, IsInPursuit 1215, UpdateEachFrame 1238: the original's
  561c70..562360, in that order;
- **pass 2**: Initialise 59 (a forward call to ClearQdCrimes), Reset, RegisterCrime 399, RegisterCrime_Immediately,
  SetWantedLevel 428, CheatWantedLevel, SetWantedLevelNoDrop, ClearWantedLevelAndGoOnParole 521,
  WorkOutPolicePresence 644 (CPool's GetSize/GetSlot at the unit's end, and Magnitude), UpdateCrimesQ 756 (a forward
  call to ReportCrimeNow), IsClosestCop 1026, ComputePursuitCopToDisplace 1105, RemovePursuitCop(CCopPed *) 1195, and
  RemoveExcessPursuitCops 1229: the original's 562390..562c40, in that order;
- **passes 3 to 5**: Update 116 and the static CanCopJoinPursuit 992, then the const one 974, then SetPursuitCop 1165:
  the original's 562c90, 562f60, 562fb0 and 563060. The static-before-const order fits this and not a single late pass.

So WorkOutPolicePresence waited in the original too, on the templates and Magnitude, and the original's PCH needn't
have instantiated anything. Its own copies say it didn't: `CPool<CPed,CCopPed>::GetSize` (4081c0) and GetSlot
(4082a0) sit in streaming.cpp's unit-end template batch, among CLinkList and CPool<CBuilding>, <CDummy> and <TxdDef>
(408160-408270), with Magnitude (4082c0) after them. streaming.cpp builds with the PCH, so a precompiled GetSize would
come out near the head of its run, not in the batch.

**What the order leaves.** In libGTASA's order (w7's trial, fm/w7/t/Wanted.lib.cpp, build matching),
ClearWantedLevelAndGoOnParole, IsClosestCop and ComputePursuitCopToDisplace come out in pass 1, and Wanted goes from 1
to 5 (link7 21 to 25). wnt (`fm/wnt`: refs.py lists each own body's references, kit/order.py sets an explicit order)
looked for the holds:

- **IsClosestCop and ComputePursuitCopToDisplace** reach CPlaceable::GetPosition, which reaches CMatrix::GetTranslate
  at .pch offset 0x4c54, 5212 bytes below GetPosition's own offset, so ours doesn't hold it. With `#include
  "Placeable.h"` right after Wanted.h (GetPosition at about 0x1000), it waits
  ([the offset gap](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)),
  and so do both callers, and passes 2 to 5 come out exactly. But nothing backs the include: Android's list is main's
  (main's Wanted.cpp:1-21, no Placeable.h), Wanted's run has no header copies to place it, and pco's fitted .pch order
  would lower GetTranslate's offset, against this hold.
- **ClearWantedLevelAndGoOnParole** (main's Wanted.cpp:674-684) has nothing that can hold it. libGTASA's columns give
  main's exact text, including `FindPlayerWanted()` with its default argument (the member at column 51 of libGTASA's
  line 525; Android's `(-1)` would put it at 53). It references IncrementStat, FindPlayerWanted (both external) and
  GetTimeInMilliseconds (.pch 0x465), and UpdateWantedLevel, a pass-1 function defined earlier, reaches the same.
  Wanted's own header IL is about 100 KB ahead of any Wanted function and the whole .pch about 58 KB, so no .pch record
  is past any of them. No implicit member, template, EH or float constant is involved. It sits between NoDrop and
  WorkOut, both pass 2, so in any order where they are pass 2 it must have been held. All that's left are its
  row-less lines (libGTASA's 524 and 530): dead text that refers to something later, which would be a #4216 stand-in.

A fitted order (main's with four moves and the Placeable.h include, `fm/wnt/Wanted.e2.cpp`) builds matching and takes
link7 from 21 to 20 (Wanted 0), but it isn't libGTASA's order and the include has no backing: a score fit, left to
the maintainer. Each model leaves one Wanted function unexplained (main's order: WorkOutPolicePresence; libGTASA's:
ClearWantedLevelAndGoOnParole), and Wanted stays at 1.

w7 also checked replay's five (hlb's conclusion stands: ??4CPlayerInfo's first user would have to come between
IsThisVehicleUsedInRecording and RestorePlayerInfoVariables, and ??4CPlayerPedData's between IsVehiclePoolConversionValid
and StorePlayerClothes, where nothing is emitted) and CTaskSimpleRunTimedAnim's children (already in libGTASA's order;
script8's copies agree with the first-child rule). None of the 21 has a base with an implicit destructor.
