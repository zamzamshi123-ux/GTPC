# 2026-11-18: hd44, 759790: Android's bestOffset = 0 read against the exe (notes only)

**Done:** `_TriStripStripTris` (759790, #346) is still a draft at 88 / 36. I started from Android's `bestOffset = 0;`
at the pass top, the form hd42 found gives the liveness the exe needs. I diffed it against the exe, logged its drops
with hd42's hooked VC6, ran hd32's permuter on it, and tried other spellings of the chain.

**Learned:**
- The exe writes bestOffset in every arm of the chain. Arm 3 is `xor eax, eax`, and the two inner if/elses are
  `setg al; inc eax` and `setle al`, so both of their arms are written. With every arm kept, the pass-top `= 0` is dead
  and the bytes are the if/else form's (85 / 40).
- The liveness needs an arm that doesn't write bestOffset, and each such arm costs code the exe has. Arm 3 empty is
  190 / 79, the inner `= 0` arm empty 186 / 50, and both 200 / 53. Android's whole pass is 205 / 117, and 166 / 85 with
  the exe's select at the top.
- In the forms with an empty arm, bestOffset leaves the 17-range drop set, as hd42 wanted, but the zero then takes ebp
  at the pass top. The permuter took the inner-empty form from 50 to 43 masked lines and no further.
- Other spellings of the chain: `?:` arms are 102 / 39. The chain assigning cacheOffset, with `bestOffset =
  cacheOffset;` after it, is 83 / 40, and 43 / 4 with hd42's best forcing (45 / 4 before). The arms' register is still
  edx where the exe has eax.

**Decided:** notes only. Android's text doesn't give the liveness without changing the arms' code.

**Next:** the region property hd42 found (one region over all five arms) has to come from something other than a
pass-top initialiser.
