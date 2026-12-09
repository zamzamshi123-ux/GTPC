# What libGTASA's location lists settle, and what they don't

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: tools

**Symptom:** a FAKEMATCH tag rests on an initialiser, a constant flag or a dead local that Android's text doesn't have,
and the question is whether the original declared it that way. #2640 reads the answer off a local's DWARF location list
(`llvm-dwarfdump --name=<local> lib/armeabi-v7a/libGTASA.so`). Three cases from fmE6 show how far that goes.

**Try:** compile Android's own file with r15c (Android's `tools/cc.sh` with `GTASA_CLANG=linux`, as line-diff does,
about 2 s per variant), once per candidate text, and compare the local's location list with libGTASA's.
- **An initialiser:** a `DW_OP_constu` range that starts at the declaration's offset from the function's start comes
  only from `T x = c;`. A store in an arm doesn't give it, and neither does the variable with no initialiser.
  CCam::Process_AimWeapon (521500): libGTASA has `constu 0` from +0x4a for both StickAlphaOffset and StickBetaOffset.
  r15c gives that for exactly `= 0.0f` on both, so the original declared both with a zero. PC matches only with
  StickAlphaOffset's (#2216; with both it's 1666 bytes off).
- **A flag that's never set:** a single `DW_AT_const_value` means every value the local ever held was that constant.
  CWeapon::FireSniper's bFiredByPlayer is `const_value (0)` in libGTASA. Android's text, which has
  `bFiredByPlayer = true;` in the player arm, gives a location list (`constu 0`, then `constu 1`). So mobile never sets
  it, and any reader of it is dead from mobile's front end on (#2269).
- **Dead aggregates can't be settled:** r15c gives a dead `CVector` local no location whatever its initialiser
  (none, `(0, 0, 0)`, the target's members, a copy), the same as libGTASA's DoBulletImpact VecTarget, so the DWARF
  says nothing about #2403's arguments. A dead float initialised from a load (`float fOldZ = GetMatrix()...z;`,
  #2514) has no location either.

Scanner: `build/fmE6/at/initscan.py` in the fmE6 worktree (copied to `helpers/fmE6/`) lists each local whose location
starts with a constant, and its offset from the function's start. Most hits are loop counters and assignments in arms,
so check every hit against an r15c compile before trusting it.
