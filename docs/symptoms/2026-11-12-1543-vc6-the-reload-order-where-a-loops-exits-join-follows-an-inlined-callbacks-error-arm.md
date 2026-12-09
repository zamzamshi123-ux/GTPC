# VC6: the reload order where a loop's exits join follows what an inlined callback's error arm does

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: locals

**Symptom:** two values kept in registers ahead of a loop, whose registers the loop reuses, are reloaded where the
loop's exits join in the other order: `mov ebp, [newClump]; mov esi, [clump]` where the original has
`mov esi, [clump]; mov ebp, [newClump]`, and everything else matches. Seen in `RpClumpClone` (749f70, baclump.c,
4 bytes), whose atomic loop is the inlined `RpClumpForAllAtomics` with `ClumpAtomicCloneAndAttach` inlined into it.

**Seen**, in a scratch model under VC6 `/O2 /G5 /Ob2` (a clone function with a status struct, an inlined list walk
calling an inlined static callback, the struct's `nw` and the argument `c` reloaded at the join):

- With the callback's no-frame arm as `destroy(n); err(5); return 0;` the reloads are `c` first (the original's order);
  with RWERROR's shape there, `do { E e; e.a = 2; e.b = rwerr(5); errset(&e); } while (0);`, they're `nw` first
  (the draft's).
- Within that arm: `err(5); err(6);` gives `nw` first, `err(rwerr(5))` `c` first, a global error struct `nw` first, and
  RWERROR's two stores the other way round (`e.b = rwerr(5); e.a = 2;`) `c` first again. The error local's name, scope
  (block or function), type (`int e[2]`), and the order or names of the outer function's locals change nothing.
- In `RpClumpClone` itself, the RWERROR with its two stores swapped changes the error arm's code (the original stores
  the plugin ID ahead of the `_rwerror` call) and leaves the reloads as they were, as does `break` for `return clump`
  in `RpClumpForAllAtomics`; moving RWERROR ahead of `RpAtomicDestroy`, or dropping either, changes the frame and the
  inlining (415 to 490 bytes), so those say nothing about the reloads.

**Try:** the order is decided by the arm's contents, not by declarations, so it is no help to reorder locals. Look for
a form of the callback's error arm (or of the inlined `RpAtomicDestroy` before it) that keeps its code and changes its
statements; the model says the arm's statement sequence is what VC6 reads.
