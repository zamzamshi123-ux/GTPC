# 2026-11-13: u6scan, a prologue scan of the game drafts, and FightStrike

## Done

- **Prologue and frame scan** of all 125 cl 13 game drafts (and the 53 RenderWare ones for reference), each draft's
  object from `build.py --nonmatching` against the original's bytes: ebp or esp framing, an `and esp, -8` aligned
  frame, the exception frame, the frame size, the saved registers and the order of their pushes. No draft has an aligned
  frame or ebp framing on one side only, so #2304's lever (U6) has no other target on main. 18 game drafts differ in
  frame size, 5 in the saved registers and 6 only in where a save is pushed.
- **CTaskSimpleFight::FightStrike (6240b0) matches.** Its frame was 0x18 bytes short: the sphere loop's vecDelta, which
  it hands to FightHitPed by reference, was computed on the x87 stack and never stored, because FightHitPed (above it
  in the file) never reads that parameter and cl uses what it recorded about FightHitPed. Android's FightHitPed has the
  unused `CVector vecStrikePos = vecHitPoint + vecDelta;` (from its DWARF); with it, FightHitPed's bytes don't change and
  FightStrike's frame, temporaries and every offset are the original's. Symptom 2026-11-13-2130-*.
- Logged every draft unit with the logging compiler and looked for locals with no live range (the sign vecDelta had):
  no other draft has one of a struct's size.
- U7 (dead 16-bit stores): 455000 with `volatile eWeaponType WeaponType` gives the original's store and slot (54 -> 51
  differing instructions) but not its block layout, as solo2 found for 68dc60; a uint16 argument inlined away (68dc60)
  and a dead pointer to the positions (563950) leave nothing. Notes in the three comments; nothing kept.

## Learned

- A frame smaller than the original's, with a local whose address goes to a function defined earlier in the file, can
  be the callee's fault: look at what the callee does with that parameter before changing the caller. Android's
  DWARF-only locals in the callee are a natural way to give it a read.

## Next

- The other frame rows of the scan have causes in their comments already (packing, loop strength reduction, a call
  inlined that the original makes); none is the callee pattern by the log's sign.
