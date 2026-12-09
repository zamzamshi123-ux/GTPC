# player.cpp and TaskPlayer.cpp drafts

## Done

Of the 16 drafts left in #50 (player.cpp, with the replay.cpp functions filed under it) and #264 (TaskPlayer.cpp), seven
now match:

- `FindPlayerCentreOfWorld` (56e250): `FindPlayerVehicle` tests the ped and its in-vehicle flag in one condition, which
  gives its inlined copies the original's result register. `FindPlayerVehicle` and every other caller in player.cpp
  compile the same either way.
- `CPlayerCrossHair::Update` (56ec80): Android's parentheses in the up term, `(TargetY * Tan(...) / AspectRatio)`.
- `CTaskSimplePlayerOnFoot::PlayIdleAnimations` (6872c0): the search for a playing idle anim is a `while`, so the
  random number call after it stays out of line (logging compiler: weighted 45 as a `for`, 89 as a `while`).
- `CTaskSimplePlayerOnFoot::PlayerControlZeldaWeapon` (687c20): the heading branch builds its own `vecDesiredDirection`.
- `CTaskSimpleSwim::ProcessSwimAnims` (6899f0): the `SWIM_IDLE` stores are the else of positive anim tests.
- `CTaskSimpleSwim::ProcessPed` (68b1c0): Android's early returns (the zero register), `SWIM_PLAYER_TARGET_RANGE` for the
  original's 0.5 at 870878, and parentheses round the gasp test's product.

Drafts improved: `CPlayerInfo::Process` (56f8d0: with TaxiTimer's statement ahead of Score's, everything but the taxi
fare block matches), `PlayerControlFighter` (tests `nBreakOutCommand > 0`, the original's `jbe`) and
`ProcessLookAroundCam` (`CamPos` built by assignment).

## Learned

Six symptom files, 2026-11-11-1553-*. Also:

- `PlayerControlFighter` (687530) is count-sensitive like the x-term drafts: 1 or 3 extra valued probe locals give the
  right size and leave 16-18 bytes (a dot product's x and z terms and a `MagnitudeSqr`'s terms swapped), 0 or 2 the
  0x6f6 version. No natural change found that lands on a matching combination.
- `CPlayerPedData::operator=` (45c4b0): `dual.py` says VC10 compiles our source to Steam's 460b10 (likely pair), but the
  cl 13 side isn't equivalent: the first nine bit copies of the flags word at 0x34 are missing in our base, where
  HOODLUM nopped SecuROM's check, so it can't be recorded dual.
- The #1706 greedy parentheses search (single-line assignments) found nothing in `ProcessControlInput`,
  `ProcessLookAroundCam`, `RecordThisFrame`, `Process` or `ProcessPlayerWeapon`.

## Next

`IsThisVehicleUsedInRecording` (45de40) and `sub_45d060` (45d060) are register and scheduling differences only; the big
ones (`ProcessPlayerWeapon`, `CTaskSimpleSwim::ProcessControlInput`, the replay recorder and
player) are where they were.
