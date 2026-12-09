# CPickup::Update and CStats::ConstructStatLine

Two big functions left untried by #1201 and #1198. Branch `pickup-update-statline-zsrv`.

## Done

- `CStats::ConstructStatLine` (`55a780`, 0x1180) matches. Android's text with its `STAT_*_LINE` macros, the eight stat
  lists declared `extern "C"` with no size, and PC's differences: the hours bounds of the pilot ranking inclusive
  (`FlightHours <= 0` ... `<= 100`), the least favourite gang loop to `< PEDTYPE_GANG9` with an unsigned count and the gang
  stored before the count, the weapon skill loop to `lwt < 11` with a third `STWE%d` form and `sprintf` for the `WS_`
  labels, and no `FindPlayerPed` null tests. cl inlines BuildStatLine, GetStatValue and SafeToShowThisStat where the
  original does by itself (symptom file of this date). `CStuntJumpManager::GetNumStuntJumps` added to stuntjump.h as
  Android has it.
- `CPickup::Update` (`457410`, 5280 bytes) is a draft. PC's help message is a switch on `CPad::GetPad(0)->Mode` over
  PU_CF1/CF3/CF4 with the 4-argument `CHud::SetHelpMessage`; the property needs `CollectPickupBuffer` and shows its price
  only while no help message is up; the 2P pickup reads `CPad::GetPad(1)->InputHowLongAgo()`; the save game test is
  `!(MI is one of three) || CanPlayerStartMission()`; the frenzy test nests the weapon tests; the empty-slot branch is
  the else of `PlayersWeaponInSlot != UNARMED && (ammo || WeaponGroupSharesAmmo(Slot))`; the regeneration times are a
  switch. `CGameLogic::vec2PlayerStartLocation`/`f2PlayerStartHeading` declared.

## Learned

- What's left of Update is register allocation alone (about 430 of 1570 instructions): the original keeps `this` in
  `ebx` and `&pObject` in `ebp` outside the pickup part and 370 in `ebx` inside it, ours `this` in `edi` then `ebx`.
  Declaration orders, the 370 tests' types and a reference for pObject didn't move it. The draft's comment has the rest.
- A flag the original sets with an `if` where Android ORs or assigns a comparison (symptom file of this date).

## Next

Update: find what makes cl give `ebx` to the constant 370 in the pickup part. That is probably what decides the rest.
