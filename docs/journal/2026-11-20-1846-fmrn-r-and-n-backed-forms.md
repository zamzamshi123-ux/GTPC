# 2026-11-20: fmrn, backed forms and existing classes for FAKEMATCH classes R and N

**Done:** ten tags under five R/N issues are gone, each either replaced by the form libGTASA's evidence gives or noted
under a class the maintainer has already accepted (#3296, 2026-11-20). #3418 has nothing left and closes.

- **#3418, U (six sites).** The `default: pSubTask = NULL;` in the six CreateSubTask switches (626ac0, 6287a0, 628a70,
  628da0 in TaskAttack.cpp, 641530 in TaskCar.cpp, 64a5f0 in TaskCarAccessories.cpp). crD's splice test (r15c,
  Android's file) gives libGTASA's code, location lists, inlined calls and scopes with the default, and its store has
  no row (it merges with the initialiser's): libGTASA can't tell it from Android's text, and cl rejects every other
  plain form tried. That's class U, so each tag is a note.
- **#2387, U (Planes.cpp).** `MAX(0.1f, 1.0f - fSpeed)` in CPlane::ProcessControlInputs (6cadd0): mac compiled
  Android's Planes.cpp under r15c with either operand order and got the same code and rows (row 438, the macro's
  column). U as well.
- **#2387, libGTASA's form (Stats.cpp).** CStats::DecrementStat (559fa0) loses the invented `fNew`: libGTASA's DWARF
  has no local there and row 378's `=` at column 26 is `StatTypesFloat[index] = CMaths::Max(...)`. On today's main it
  gives the same bytes, ConstructStatLine included.
- **#3489, K (Init_overlay.cpp).** CTimeCycle::Initialise's invented `fAzimuth` becomes the literal `-2.3561945f`,
  the float that `-3.0f * PI / 4.0f` rounds to. cl folds Android's product in double, so the low bits differ: the
  same footing as #1075's `0.10666668f`, which K covers. libGTASA's DWARF has no local there, and now ours has none.
- **#3489, scope (PedGroup.cpp).** CPedGroupMembership::IsFollower's `i` moves to function scope, as libGTASA's DWARF
  has it (same bytes). The `b` result flag stays tagged.
- **#2933, T (two sites).** The bare braces round weather.cpp's `vel` (CWeather::AddSandStormParticles) and
  TaskPlayer.cpp's `vec2DStickVector` (PlayerControlZelda) give the same bytes as the locals at function level, as
  their tags said. Equal forms, so T, with the alternative named.
- **#3464, S1/U (AEPedWeaponAudioEntity.cpp).** Service's `if (pWeapon)`: PC's asm executes the test, and r15c gives
  libGTASA's code and DWARF with or without it.

**Found:** #1118's `pLocalVar` in COMMAND_ADD_FLOAT_VAR_TO_FLOAT_VAR is contradicted by libGTASA's location list,
not only by Android's text: only `pGlobalVar`'s range covers the case's block (32b8ee-32b8f8). dwcmp can't show this,
as it compares location shapes. #2165's `alpha` is still contradicted: the for's `i` is missing from libGTASA's DWARF
too, but an r15c splice keeps a body local. Both are in
[2026-11-20-1846](../symptoms/2026-11-20-1846-which-local-a-merged-switch-case-used-is-in-the-location-list-ranges-not-dwcmps-shapes.md).
The grading of the R and N issues that are still open is on #3296.

**Gates:** see the pull request.
