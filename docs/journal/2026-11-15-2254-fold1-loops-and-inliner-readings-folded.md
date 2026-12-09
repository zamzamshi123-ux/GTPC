# 2026-11-15: fold1, the loop passes' and the inliners' readings folded by hand

**Done:** 27 long write-ups of 2026-11-13 to 2026-11-15 folded into decompiling.md, each keeping a `Folded into` line.

- New **Loops** section under the logging compiler (6): rotation and what stops it, the unroller's refusals and
  factors, the loop optimiser's 100-block limit, walking pointers and counters, the latch's step order (2130, which
  corrects 2041's "the use order doesn't change it"), and VC6's invariant hoisting.
- **Loops and 16-bit values** (9): element pointers in unrolled loops, VC6's biased and stepped destination pointers,
  loop exits at the keyword's or an `&&`'s column, statements written in both arms at a body's end, initialisers at the
  loop, the comparison sweep, and VC6's restarting list walk.
- **cl 13's inliner weights** (9): every `for` with an increment leaks, read in the front end; a callee's loop term in
  `weighted` (2133, which explains 1201's "about twice"); switch cases weighed by their lowering; the constant-argument
  bonus and the caller flag that's only a static initialiser's; and the invented levers (`do ... while (0)`,
  `__forceinline`).
- **VC6's inliner** (3): `__forceinline` copies past the budget, depth in Android's call tree, expression arguments as
  `$T`s.

**Next:** count-fragile functions, the debug info, CMaths and CVector's headers, inline copies, tools, exception
handling, the rest of 2026-11-13 to 11-15 and then 2026-11-07 to 11-12's long files; the link pass last.
