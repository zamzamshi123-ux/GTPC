# 2026-11-15: the dead stores of 455000, 563950 and 68dc60 are late-folded readers, not escapes (deadst)

**Done:** read the three functions whose dead store #2561 left open against its rule, with tiny logging compiles
(t30-t41.cpp in helpers/deadst, with vr.py, a variant runner, and the variants in v/) and variants through try-func.

- Escape is ruled out for all three. 455000 with `&WeaponType` in `if (0)` or under a false flag: 4 bytes off (the
  frame is 14h, the escaped local takes its own slot). 563950 needs both positions in one slot; 68dc60's store sits
  right before the return, which an escaped local never keeps.
- What the late fold needs: the value must have two uses in live code that dies only with the flag (a test and an
  arm); with one use, cl forwards the copy to its source and nothing is stored
  (docs/symptoms/2026-11-15-1112-*).
- 455000: matches without volatile with such a reader. FAKEMATCH #2610 stays (invented text); comment updated.
- 563950: matches, and so does all of World.cpp under /DNONMATCHING (566510 calls it as the original does). Still a
  draft for the same reason; the form is in its comment.
- 68dc60: the exact `xor edx, edx; mov dx; mov [esp + 58h], edx` in pPed's slot, but the store block lands after the
  random test (1689 bytes, against 1405 for the draft). Six shapes of the reader and Android's bProbabilityOfChase
  if/else give the same layout.
- No other open FAKEMATCH or draft uses volatile, a dummy read or `__asm` to keep a store (the cdstream and
  loadingscreen volatiles are Android's text; osw.cpp's `__asm` is real assembly; RenderWare's are the RW agents').
