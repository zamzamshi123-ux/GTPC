# 2026-11-10: CCarAI::UpdateCarAI and its helpers

**Done:** `CCarAI::UpdateCarAI` (41da30, #24) is a draft, from Android's source: same size as the original (0x2d70), 139
bytes off, all in which inlined `GetPosition()` pairs with which term of the missions' distances. Its same-file helpers
match: `FindSwitchDistanceFar` (41bf70), `EntitiesGoHeadOn` (41cd00) and `MellowOutChaseSpeed` (41d3d0), with
`BackToCruisingIfNoWantedLevel` (41bfa0) equivalent (the crack's near `je`s). Those four were filed under `Ped.cpp` and
`Placeable.cpp` by address, but they're carai.cpp's. `CTaskComplexSequence::Contains`'s out-of-line copy (41bf10) matches
too but stays in asm: only the draft calls it, so the matching build doesn't emit it.

**Learned:** PC's differences from Android's source: the law-enforcer mission list is in the order 4, 2, 5, 3, 43, 44, 54,
55; `LastTimeMoving` and `LastTimeNotStuck` are two stores; the stuck time starts at 1000; `WhatToTryForReverse` steps by
`% 4` and its switch has cases 0 to 3 and no default; the steering clamp on `AngleDiff` is two `if`s; `MAX(0.001f, ...)`,
`MAX(1, 10 - GangMembers)`; `DesiredMultiplier` starts at 1.0; the wanted check before the water/land test is `> 0`;
`bOnLand` is declared first; the upside-down test is its own `if`, not an `else if` with the temp-action switch;
`GetIsLawEnforcer() && Distance < 10.0f` with `&&` (not Android's `&`) in `MISSION_APPROACHPLAYER_CLOSE`, whose wait is
`!= 523 ? 2500 : 20000`; `FindPoliceBikeMissionForWantedLevel` is inlined. Defining `FindSwitchDistanceFar` above the
function let cl keep `pTargetEntity` in `edi` across it (docs/symptoms). The rest moves with the count of inlined
temporaries ahead of each case, with a period of 8 dead `GetPosition()` statements (docs/symptoms).

**Next:** find what in the original adds or removes temporaries ahead of the cases; the inline headers (`GetPosition`,
`FindPlayerCoors`' callers) are the first suspects.
