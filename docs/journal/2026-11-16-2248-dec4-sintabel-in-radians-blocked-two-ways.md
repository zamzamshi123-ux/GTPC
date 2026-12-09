# 2026-11-16: SinTabel/CosTabel in radians, blocked by sprite2d.cpp and by one bracket (dec4)

**Done:** nothing landed. fxEmitter.cpp's copies 4a1340 and 4a1360 (`CMaths::SinTabel`/`CosTabel` in radians) stay in
asm with two blocks written down, and one of them has a way round.

**What blocks them:**
- `CSprite2d::DrawCircleAtNearClip` (727d60) can't be written against a radians body (wl10). Its first vertex's table
  value is `counter * NDES * DEG * K` (727e20-727e2e), the step `NDES * DEG * K` is worked out once ahead of the loop
  (727e09-727e19) and the second vertex adds them (727ee6), with no multiply after. With the radians body and Android's
  caller cl gives `fadd; fmul K` (0x275 bytes against 0x270). libGTASA's DWARF records `CMaths::SinTabel(float)` and
  `CosTabel(float)` inlined there as in every other user (RotateVecAboutVec, CreateParticle and the WaterLevel
  functions), and Android's sprite2d passes radians, so on Android it's the one function. ms_SinTable (bb3e00) has no
  reader but those, so PC has no second sine helper either.
- So it's one inline with two bodies in the original. The kept copies are fxEmitter.obj's, the first of the three
  users in link order, and the linker drops later COMDATs of the same name without comparing them. Within one build cl
  gives every unit the same body, so sprite2d.obj was built against a body without the multiply: a stale object or a
  PC-only form, which the binary can't tell apart.
- A way round that works for sprite2d.cpp: Android's radians bodies in Maths.h, and the table-unit body behind a
  switch (`#ifndef SINTABEL_TABLE_UNITS`) that sprite2d.cpp defines before its includes, tagged FAKEMATCH. sprite2d.cpp
  then gets the IL it has now and matches. No declarations are added. fxEmitter.cpp's `RADTOTABLE` and WaterLevel.cpp's
  `* (SIN_TABLE_SIZE / TWOPI)` at each call go, as Android's callers pass radians.
- The second block is solo95's: with the radians bodies `RotateVecAboutVec` (4a1780) is 13 bytes off. Bracketing the
  cosine's product, `(Int32)((Arg * SIN_TABLE_SIZE / TWOPI) + SIN_TABLE_SIZE / 4)`, matches it and both copies, but
  every bracketed form (five tried, symptom 2026-11-16-2248) puts `CWaterLevel::CalculateWavesForCoordinate` (6e6ef0) 7
  bytes off (its DotProduct's sum turns round), and every unbracketed form (eight tried) leaves 4a1780 off. Bracketing
  4a1780's own products was 207 bytes off. The two functions are in different files and want opposite forms of one
  header line, so no body serves both.

**Mistake caught:** I first took the bracketed body as matching everything, as `try-func.py` said so. It had been
comparing against my own last build, which didn't match (it says so on stderr). A rebuild of the base, then the sweep
again, showed 6e6ef0. The FAKEMATCH issue opened for the switch, #2954, is closed unused.

**Decided:** left in asm. Landing them needs the switch's FAKEMATCH and a second one (an invented node in
`RotateVecAboutVec` or in 6e6ef0) to replace the untagged `RADTOTABLE`, for two 32- and 48-byte copies.

**Next:** a natural form of `RotateVecAboutVec` or of 6e6ef0 that brings back the other's operand order with the
radians bodies. libGTASA's DWARF has 10 lines between RotateVecAboutVec's `s` (306) and `t` (317), which Android's text
doesn't have; what was there isn't known.

**The drafts on the list, masked (registers and stack slots, `rank-drafts.py --stack --registers`):** none changed.
Each had a released attempt in the last few hours, and none has a statement difference left that libGTASA backs.
- `Resolutions` (745920): 3 lines, the flag test (#2876's).
- `CAEBankLoader::readAudioStreams` (4dfe30): 6 lines in 9 hunks, all one block at 4e0077-4e00ab: the same `lea`/`add`
  and `sub`/`mov` pairs in another order, the eax/ecx tie SalihOPP's #2942 records.
- `CTaskSimpleFight::ProcessPed` (629920): 7 lines, the combo-data compare at 629c4e-629c87 scheduled the other way
  round (the `cmp ..., 9` and the `movsx` of +24h on each other's side), zsrv's #2930 ranges.
- `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0): 71 lines, and `CPickup::Update` (457410): 147, both rewritten
  by the crack (R): asm27's and SalihOPP's readings stand (the pAnim/tv1778 colouring tie; 370 and `this`/&pObject's
  homes).
- `CMenuManager::PrintMap` (575130): skipped, as zsrv's asm27-c claim of 21:43 is live.
