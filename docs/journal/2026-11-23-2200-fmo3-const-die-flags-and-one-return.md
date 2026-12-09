# 2026-11-23: fmo3, const-DIE flags, single returns from the epilogue row, and FindPlayerVehicle's nested test

**Job:** fmo2's leads: the const-DIE sites loc's sweep left out (#3489's body: differences Android's text shares),
with CheckForThreshold-style two-step forms and the epilogue-row rule; #2515's player.cpp:406; then open tags whose
reasoning rests on a flag being "never assigned" or on return structure.

## Notes as I go

### FindPlayerVehicle (56e0d0), #2515: LANDED

The tag read libGTASA's rows as Android's `if (!...bInVehicle) return NULL;` inside `if (pPed)`, which cl gives
for the function but not for its copies inlined later in player.cpp. The columns say it isn't a `!` test: 1518 has
one column, 7 (the condition's, depth 2 in this file's tab spacing). Under r15c Android's `!` gives two (the `!` at
the condition's column and the load one on), `== false` gives two (the condition and the operator), and a positive
`if (...bInVehicle)` gives the one. With the remote test and the return a depth further in (1523's columns then
differ only by `if(` against `if (`, a layout-only `kw`), the form is `if (pPed) { if (bInVehicle) { ... } } return
NULL;`. cl gives PC's bytes for the whole of player.cpp (try-func 0 failed), inlined copies included. Tag gone.

### CTaskSimpleFight::ChooseAttackPlayer (624710), #3818: found, left to i3818

`i3818` had claimed all of #3818's tags (20:09) before I got here, so this one isn't in my PR: I reverted it and put
the form and measurements on #3818 for them. What I measured:

The tag kept a return in the m_fDesiredHeading store's branch and one after it, because Android's `if (fBestHeading >
-10.0f) pPed->m_fDesiredHeading = fBestHeading;` is 23 bytes off. fmo2's rule decides it: libGTASA's epilogue is on
1647:2, the one-tab `return nChosenMove;` at the end, so the original has one return statement. Android's text has
two (the ground-target path returns early) and r15c puts its epilogue on the `}` (line-diff's `=shift ... 1647: ours
[1] orig [2]`). So the ground path sets the flag instead: `bLookForTarget = false;` where Android returns. Its DIE
stays libGTASA's `const 1` under r15c (the store's dbg.value goes with the folded block, as with Android's
`if (m_pTargetEntity) bLookForTarget = false;`, whose comment says the same), the code is the same 220
instructions, the epilogue hunk goes, and with Android's plain store at the end cl 13 matches the whole of
TaskAttack.cpp (0 failed).

### The const-DIE sweep (#3489's left-out sites)

There was no list of the sites loc's sweep skipped, so I made one. From a full `llvm-dwarfdump --debug-info` of
libGTASA.so, every local with `DW_AT_const_value` in a function's concrete DIE (inlined copies are another matter:
ReportFinishedTask's inlined copies are const 0 while its concrete DIE has a location), joined by name to our
matched game functions, kept where our text assigns the local after its declaration and its name is a flag's
(`b` + capital, found, valid, ...): 265 sites. Each function's text was compiled under r15c (line-diff `--keep`, and
line-diff-fixup's text and prelude for the 90 that don't compile as they are; 52 then did) and the flag's DIE
compared. Most give libGTASA's constant already (clang drops the dbg.values of stores it threads, as fmo2 found). The
ones that don't, and what came of them:

- **CTaskSimpleFight::FindTargetOnGround (61d6f0), bPedOnGround: LANDED.** libGTASA const 0; ours (Android's
  order, the store then `fGroundRangeFwd -= 0.4f`) gives 0-then-1. The subtract's row (1707) is two lines past the
  else if's (1705), where ours puts it three on; with the subtract first, r15c gives const 0 and the same code. cl:
  TaskAttack.cpp 0 failed.
- **CVehicle::FireUnguidedMissile (6d5110), bDualCannons: LANDED.** libGTASA const 1; `= false` gives 0-then-1,
  no initialiser gives const 1 (the switch's store is its one value; `= true` does too, so the DWARF doesn't choose
  between those two: uninitialised is how PC's FireOnboardWeapon declares its own). cl: Vehicle.cpp 0 failed.
  bSimultaneousFire next to it has no location in libGTASA, which only an uninitialised declaration gives; that one
  is 1 failed under cl (the DotProduct's z product turns round at 6d5196), so its `= false` stays, now tagged
  FAKEMATCH (#3489) with that measurement: a part already there, now said.
- **CVehicle::FillVehicleWithPeds (6e2900), bAddOne: LANDED.** libGTASA const 0, Android's `= true` then `= false`
  const 1 (fmo's first-value rule). The rows fix the form: the slot test alone on 11113 (`i==-1`), the driver test
  on 11115 with its pDriver at column 10 and the `&&` at 18, which is `!(pDriver && pDriver == pPlayer)` (the
  positive test puts them two columns left, line-diff's "+2 characters"), and the next test (11123) eight lines on,
  which an else arm's store fills. `bAddOne = false; if (i == -1) { if (!(pDriver && pDriver == pPlayer)) bAddOne =
  true; } else bAddOne = true;` gives const 0, the same 98 instructions, and no hunk left from 11109 to 11123 but
  `i == -1`'s spacing. cl: Vehicle.cpp 0 failed.
- **CAEVehicleAudioEntity::ProcessPlayerJet (501650), bEngineShagged: LANDED.** libGTASA const 0; ours (Android's
  `= TRUE` with `= FALSE` in an else) const 1. The four health tests are six lines apart in libGTASA (6046, 6052,
  6058, 6064) and five in ours: one store more per arm. ProcessPlayerProp's own form (FALSE, TRUE in each arm, no
  else) gives const 0, the tests six apart, and the same code. cl: AEVehicleAudioEntity.cpp 0 failed.
- **CTaskSimpleGoToPoint::ProcessPed (66d710), bCanSprint: LANDED.** libGTASA const 0; ours (Android's `= true`,
  `= false` in both arms) const 1. Inverted, `= false` and set true where both tests pass (`!heavy && !(hold &&
  playing)`, then `!disabled && !CantSprintOn && run != runfast`), it gives const 0 and the same 379 instructions,
  and the first test's row (322: [9 10]) gets the `!` and the call one column apart as libGTASA has them (ours had one
  column there). cl: TaskGoTo.cpp 0 failed.
- CCoronas::Render (6faec0), bCurrentZTest: libGTASA const 1, ours const 0. PC's switch on LOSCheck with LOSCHECK_ON
  first gives const 1 under r15c, and cl gives PC's bytes for either case order. Android's if/else (also const 1) is
  3 failed under cl, so PC's text is a switch, and mobile's DIE says nothing about the case order of a switch mobile
  may not have had. Not changed.
- CPostEffects::SpeedFX (7030a0), bRightView: libGTASA const 0 (bLeftView too), ours and Android 0-then-1; `else
  if` for the second test changes the code (297 against 314 instructions). The lines between 5929 and 6001 hold
  more than Android has, so the form is open. Not changed.
- InteriorManager_c::Update (598f50), the first `found`: libGTASA const 0, ours 0-then-1; without the `break` the
  code changes. Not changed.
- CPedGroupIntelligence::Process (5fc4a0), bResync: Android's loop gives const 1 as libGTASA does; the tag is about
  cl's unrolled loop, not the flag. CRope::Update's bPickUpObjects1 and CWeapon::Fire's bUseTimer: ours differs from
  Android's because PC's text is PC's own (case order, PC's extra stores), already said at the sites.
  CWeapon::FireSniper's bFiredByPlayer: already explained (mobile compiled the reader out).

### Tags resting on return structure or an unassigned flag (step 3)

line-diff over every FAKEMATCH-tagged function (287 compared) for an epilogue row that isn't on the `}` while ours
is: only CStats::GetFatAndMuscleModifier (fmo2 read it: the clamps' tails are merged, no new form) and
CCustomCarEnvMapPipeline::pluginEnvMatStreamWriteCB (#2390: libGTASA's one return is mobile's single copy of the
write; PC's bytes need two, the tag says so already). ChooseAttackPlayer would have been the third, had it not
already been rewritten in my tree when the sweep ran (above). The other tags that cite const or unused locals
(pickups' bDoLightEffect, AmbienceTrack's bFadeOut, the World/PedGroup/conversations else-after-return tags) were
read; none has a form the DWARF or rows pick that cl wasn't already shown to reject.

## Learned

- A const DIE on a flag that the text both clears and sets usually means one of two things, and the r15c compile
  tells which: the value libGTASA shows is the flag's *first* one (fmo's rule; flip the initialiser and set it in
  the arms: bAddOne, bEngineShagged, bCanSprint), or a store's dbg.value was dropped with a threaded block, which can
  hang on statement order inside the block (FindTargetOnGround: the store after the subtract) or on the store being
  the only value (bDualCannons with no initialiser).
- Line spacing between a chain's tests counts the statements in each arm: tests six lines apart in libGTASA where
  ours are five apart is one statement more per arm (ProcessPlayerJet's stores).
- Columns tell `!` apart: a positive test of a member load has one column, `!x` two (the `!`, the load one on),
  `x == false` two (condition, operator), and `!(a && b)` moves a's load two columns right
  (FindPlayerVehicle 1518, FillVehicleWithPeds 11115).
- An unused local's initialiser can change cl 13's code elsewhere in the function: bSimultaneousFire uninitialised
  (as libGTASA's no-location DIE wants) turns a DotProduct's product round. Tagged rather than dropped.
- Check every issue's latest comments for a whole-issue claim before editing a tagged site: i3818 had taken all of
  #3818 an hour before I touched ChooseAttackPlayer.
