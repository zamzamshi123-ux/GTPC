# 2026-11-17: constant-first and spelling sweeps over the remaining drafts, none closer

**Done:** after Resolutions (745920) matched with `0 != (x & mask)` (#2983) and VehicleDamage's rand test lost its pads the
same way (#2986), three sweeps over every remaining draft, one change at a time, scored by `rank-drafts.py`'s masked count:
- constant-first for every compare against a constant (`==`, `!=` and the relational ones, the operator turned round), every
  bare flag test `(x & MASK)` as `0 != (x & MASK)` (`!` ones as `0 == ...`), and every bare variable test as `NULL != x`;
  over 4dfe30, 60dc50, 4c8e60, 5dad00, 629920, 4629e0, 6e1a60, 5d9900, 42de80, 6513a0 and 457410 (cl 13), and 816a80,
  754e20, 80e270, 761170, 7c9680, 759790, 8149e0, 81f360 and 75f0b0 (VC6);
- `a += b` and `a = a + b` (each way), `i++` / `++i` / `i += 1`, over the same cl 13 drafts.

Best results: 457410 281 to 280 (`MI_PICKUP_CAMERA == ...`), 75f0b0 629 to 625 (`0 < numWeights`), 7c9680 151 to 149; none
kept. Nothing else got closer. Most flips gave the same code, and the rest were worse.

**Learned:** under VC6 the order of a compare changes the code much more often than under cl 13 (7c9680: 21 of 26 flag tests and compares
change it), but none got closer here. `bytes differ` is a poor score for these sweeps: a flip that changes the function's size
can line the tail back up (629920 went 905 to 76 bytes on a flip that changed its meaning, at the same instruction count).

Also tried without a change: #2625's CanIKReachThisTarget test as `0 == (flags & WEAPONINFO_AIMWITHARM)` (18 bytes; the
original makes a bool, `shr ecx, 1; test cl, 1`, where this is `and ecx, 2; test cl, cl`), and #2637's shade bit as
`1 & (UInt8)(...)` in six forms without the dead def (4 bytes, the movzx folded as before).

**Next:** the lever fits only a byte test of a dword mask (`and r32, imm; test r8, r8`); no other unmatched code has one.
