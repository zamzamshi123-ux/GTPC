# 2026-11-19: fm3, the Game/Vehicles FAKEMATCH issues re-measured under the precompiled header

**Done:** a pass over the 17 open FAKEMATCH cleanup issues whose tags are all in src/Game/Vehicles. No tag could go. One
untagged copy of #1075's form is tagged now (comment only, no bytes changed):

- **boat.cpp's `CBoat::BlowUpCar`** writes the same `SetBuoyancyConstant(0.10666668f)` in place of Android's
  `0.008f * 10.0f / 0.75f` as `CAutomobile::SpawnFlyingComponent` does. The car's copy is tagged under #1075; the boat's
  only had a plain comment. Both are the same invented literal, so both carry the tag.

Skipped, as pad4 re-measured them less than 6 hours before: #2101, #2345, #2371, #2881.

Re-measured on main 625653ca3 (the first measurements since the game builds with the precompiled header, 2026-11-18
18:49 UTC, for most of these), `try-func.py` on the whole unit:

- **#1162** `CVehicle::SpecialEntityCalcCollisionSteps` (6d0e90): Android's `GetMatrix()` at the three sites is still 8
  bytes off at +fd. libGTASA's DWARF has the three DotProducts on one line each (1137, 1138, 1139) and the bike test at
  1141, so the original's statements are one per line; GetBoundBoxMax/Min left no inlined DIE (a reference getter leaves
  no instruction of its own), so the DWARF can't say whether the box was read through them. With GetMatrix() at the
  three sites, `CarCol.GetBoundBox().m_vecMax.y` (VehicleDamage's spelling) at all three, the first, the two MAX sites,
  or either one alone gives the same 8 bytes, so the box's getters aren't the per-site source of `$T` numbers fmE3
  looked for.
- **#2165** `CVehicle::DoHeadLightBeam` (6e0e20): Android's ternary, the ternary with `(uint8)0`, the negated test
  (`i != 2 && i != 3 ? col : 0`), the range test (`i < 2 || i > 3`) and `col * (i != 2 && i != 3)` all give the same
  319 bytes at +70: cl works `col << 24 | 0xffffff` out once per vertex for every expression form. An if/else with two
  calls is 704 off. Only a variable holding col across the unrolled copies (the tagged form) gives the original's one
  computation.
- **#2396** `CDoor::Process` (6f4040): Android's `m_fAngle += m_fAngVel;` with the tests on `m_fAngle` still differs, and
  moves ProcessImpact and ProcessPanel too. libGTASA's rows confirm the order: the += is 163:11, the state store 165-166,
  the tests 169-184, so the store between the update and the tests is the original's.
- **#1689** `CAutomobile::VehicleDamage` (6a7650): Android's `(CGeneral::GetRandomNumber() & 3) == 0` still differs. A
  scan of the original exe for `call rand` followed by a mask with 3 finds 11 sites: 10 compile to `test al, 3` (carctrl,
  Fire, Population, TaskAttack, CAutomobile's constructor) and VehicleDamage's is the only `and eax, 3; test al, al`.
  So the narrowing is particular to this site's text, not a general habit of the PC source.
- **#2552** `CAutomobile::ProcessBuoyancy` (6a8c00): without the vecSplash block it is 75 bytes off at +248, and
  PreRender, TankControl, ProcessSuspension and ProcessControl differ too: the block's symbols count towards their
  numbering as well.
- **#3027** `CVehicle::DoHeadLightEffect` (6e0a50) / `DoVehicleLights` (6e1a60): Android's two statements in the first
  block alone (6e0a50 2 bytes at +2ad, 6e1a60 4 at +738), in the second alone (6e1a60) and in both (both) still differ.
  The DWARF has no colR/colG/colB at all (nor lightIntensity or the second lightSize): the block that declares them left
  no DIE, so their types and places can't be read.

Read, not compiled (no new lead):

- **#877**: zsrv's triage (class A) already asks the maintainer to close it.
- **#1075**: every spelling of the constant fold has been measured (fm8g, nearmiss). Only a value rounded to float
  between the multiply and the divide gives 0x3dda740f (8/75 itself rounds to 0x3dda740e), and nothing backs a local or a
  split statement.
- **#1640**, **#1985**: renum re-measured both under the precompiled header at 02:36 today.
- **#2712**: the same shape as #2552 (rowless lines 3496-3572 in libGTASA); nothing new says what took the addresses.
- **#2924**: the original's order puts nullsub_428 between `AddHeliSearchLight` (6c45b0) and `Pre_SearchLightCone`
  (6c4650), and Android's Heli.cpp has nothing there but RenderAllHeliSearchLights, SearchLightCone, GenerateHeli and
  TestSniperCollision, which all have bodies.
- **#3053**: moving the body to Vehicle.h needs Stats.h there, which every unit including Vehicle.h (the count-fragile
  ones among them) would read, and Game.cpp's own partial CStats retired; and libGTASA puts the body in Vehicle.cpp, so
  the header isn't backed either.

**Next:** none of these has a lead left that the issues don't already list. #2552 and #2712 wait on text for the dead
splash and wave code; #1162 on a source of `$T` numbers that differs per site.
