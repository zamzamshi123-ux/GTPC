# cl 13's loop optimiser: counters, pointers and the 100-block limit

Folded into docs/decompiling.md#loops on 2026-11-15.

Family: loops

**Symptom:** a loop's top or end differs only in how it walks its arrays: ours counts down (`dec`) where the original
keeps an index counting up and compares it with the limit read again from memory (or the other way round); ours walks one
pointer where the original walks several, or the reverse; or `i * 36` comes out as `lea r, [i + i*8]; shl r, 2` in one
build and as `lea r, [i + i*8]` with `[r*4 + base]` in each address in the other.

**Try:** read the loop against these rules, all from tiny cases with the logging cl 13 (`build/iv/t1.cpp`-`t10.cpp` on
branch `game-ivsr-study-zsrv`) and C2's own code (`ida/ivsr/NOTES.md`):

- A loop that spans more than 100 blocks (C2's `-Loop#` default, checked in `loop_opt_walk_loops` at 1074b10b by block
  numbers, last minus first plus one) gets no loop optimisation at all: no pointers, no count-down, no unrolling.
  `CProjectileInfo::Update`'s loop is one, in the original too. There `&a[i]` is plain arithmetic: when two addresses
  share `i * 36` as a temporary it is `lea; shl 2`; when the second address is read through the element pointer
  (`p = &a[i]; p->m`) the pointer's sum is folded into both addresses and only `i * 9` is a temporary, scaled by 4 in
  each (`[r*4 + a + 16]`, then `lea p, [r*4 + a]`).
- In an optimised loop, every address whose element size isn't 1, 2, 4 or 8 becomes a walking pointer. All addresses
  made from the same counter with the same element size share ONE pointer: fields of one element (the others as `lea`s
  or displacements from it), two arrays (the second addressed as `[diff + p]` after a `sub`), separate `&t[k].f`
  expressions. Addresses with different element sizes get one pointer each. Pointer variables the source steps by hand
  are a group of their own: three stepped by the same size share one pointer (the others as `[d + p]` with the
  difference in a register), but that pointer is not merged with the counter's pointer of the same size (two `add r,
  5Ch` steps). C2 only pairs candidates of the same basic induction variable and step.
- The counter survives only when something still needs it: a use as a value, an index of a 1-, 2-, 4- or 8-byte array
  (`[base + i*4]`, which then makes no pointer), or a limit C2 can't prove constant over the loop (a global, or a
  parameter whose address is taken). A surviving counter counts up (`inc`) and is compared with the limit re-read from
  its slot when a call in the loop leaves no register for it. Otherwise the test is replaced: a constant limit compares a
  walking pointer with its end (`cmp esi, a + 1152`); a variable limit becomes a down-counter set to the trip count
  (`dec r; jne`).
- At the latch the counter's `inc` comes first, then one step per walking pointer. The steps' order is NOT the order the
  statements use the pointers in (12 orders of three uses, same steps), but it changes when two same-size addresses are
  merged: in a copy of `CSkidmarks::Render`'s loop, one vertex (or the second as `v[1]`) steps SidesX, vertex, aPoints,
  as the original does, and the second vertex as `m_3d[i*2 + 1]` (Android's text) steps SidesX, aPoints, vertex, as our
  draft does. The order's exact key wasn't found.

What's still open: what keeps the original `CGrassRenderer::DrawTriPlants` (5dad00) from merging its three
same-stride pointers and from replacing TriIdx; no tested source shape does both (C2 refuses a merge in
`loop_strength_reduce_pair_ivs`, 10742b27, for a different basic induction variable, step or type, or when both
candidates are flagged).
