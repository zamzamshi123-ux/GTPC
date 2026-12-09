# 2026-11-08: TaskAttack.cpp part 6 (#254): AimGun and the two ProcessPeds

**Done**
- Merged parts 4 and 5 (#1047, #1068) in first. Parts 1-3 reached main as squashed commits, so the stacked branch
  conflicted with them throughout (add/add on TaskAttack.cpp): resolved with part 3's tip (17bf32a67) as the merge base
  per file, then removed the declarations both sides had added (Ped.h, PedIntelligence.h, TaskBasic.h, TaskGangs.h,
  TaskTypes.h, Vehicle.h) and fixed TaskGoTo.csv's and TaskPlayer.csv's alias rows for labels part 4/5 renamed or
  compiled (`??0CTaskSimpleGunCtrl...`, `requirePistolWhip???`).
- `CTaskSimpleUseGun::AimGun` (61ed10, labelled `CTaskSimpleUseGun__TurnPedHandAndHead`) matched at the first try with
  Android's code and PC's differences: no gas-tank target, the torso turned towards the target's own position.
- `CTaskSimpleFight::ProcessPed` (629920) and `CTaskSimpleUseGun::ProcessPed` (62a380) are drafts, each a layout
  difference away (their comments say what).

**Learned**
- Where the reference to the current combo is declared decides whether cl keeps a zero register in 629920 (symptom file).
- Adding anything to `CWeaponInfo` moves `CEventHandler::ComputePotentialPedCollideResponse` (added to the existing
  symptom file).
- 62a380 needed `IsWeaponFlagSet` for its flag tests (shr/test), `> GCOMMAND_NONE && < GCOMMAND_RELOAD` style bounds
  where Android has `>= AIM && <= FIREBURST`, `RemoveStanceAnims(pPed, -4.0f)`, a double `0.0` for the attack-button
  counter, and `cur < total || delta >= 0` for Android's `!(cur >= total && delta < 0)`.

**Decided**
- Part 5's four drafts (FightHitCar, ChooseAttackPlayer, FightStrike, SetMoveAnim) stay as they were: none is in a
  crack-moved range except ChooseAttackPlayer's first bytes, and its difference is at the end, so none can be
  `--equivalent`.

**Next**
- 629920: get cl to keep the inlined `GetAvailableComboSet`'s RequestAnimations block in line.
- 62a380: find what makes the original put the pistol-whip cancel and the blocked-position body after the epilogue.
