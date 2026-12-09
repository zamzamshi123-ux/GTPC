# Android's own text over every game draft (andr)

`helpers/gp3e/andr.py` (#2028) run over all 267 cl 13 game drafts on main 20ac63399: for each, Android's body with the
draft's signature, as is and with `== true` dropped, batch-compiled and scored by normalised instructions (nd, and ex
with stack offsets). The full table is in `~/.cache/gtasa-pc/nearmiss/android-text-scores.txt`.

- 236 drafts have an Android definition the script finds (29 don't: d3d9raster.c statics, PC-only helpers; 2 aren't
  found by bt.py). Android's text compiles as is for 135 of them; 101 hit PC naming/type differences (GxtChar, PC's
  CPad/CMessages signatures, private CColPoint members, enum names PC's headers lack).
- None matches. Android's text is at least 30% closer than the draft for five: 563950 and 62cce0 (both claimed in the
  last six hours, left alone), 604500, 6240b0 and 68e950. Eight more score slightly better, 26 the same, the rest worse.
- Five of the low-error non-compiling ones were ported by hand (only the names fixed) and all score worse than their
  drafts (4f99d0 27 vs 16, 62a380 314 vs 183, 6b9250 791 vs 19, 5e2530 207 vs 6, 630600 121 vs 64): the old drafts'
  departures from Android are the asm's.

The three taken:

- `CTaskSimpleFight::FightStrike` (6240b0): Android's `pPed->GetMatrix()` at both sites (for `*m_pMat`) and its
  `aRadius + GetBoundRadius()` order take it from 110 to 46 normalised (207 to 88 with stack offsets), keeping PC's
  piece type for FightHitObj and `>= MHIT_LEVEL_HIGH_LONG` (the `> MHIT_LEVEL_BEHIND` spelling is 5 worse). Left: the
  frame (0x18 short) and the sphere loop's vecDelta copy.
- `CCollisionEventScanner::ScanForCollisionEvents` (604500): 323 to 194 normalised, but 362 to 365 with stack offsets.
  The gain is all from dropping PC's empty-bodied test (cl compiles it in full, ~65 instructions); Android's dead
  `MagnitudeSqr()` is in its place. Kept since the task's measure is the normalised count; the note says both.
- `CTaskComplexKillCriminal::ControlSubTask` (68e950): unchanged. Android's text only scores better because it adds
  CruiseSpeed as an int; with the asm's float `+ 10.0f` and the weapon test it is the draft exactly.
  The generators' only big gains (241 to 100-189) swap a `DirToTarget = a - b;` with the magnitude line after it,
  which changes the meaning; the original calls CVector's operator- out of line there, so this looks like an inline
  budget running out part-way through the function (#1919, #1941).

So the sweep says the old drafts are mostly past Android's text already; where Android's is closer it is through an
accessor (GetMatrix) or operand order the draft had moved away from, or by dropping a statement the asm needs.
