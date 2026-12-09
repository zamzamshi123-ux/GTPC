# cl 13 unrolls a loop unless it stores a constant through an indexed address (when cl 13 unrolls)

Folded into docs/decompiling.md#loops on 2026-11-15.

Family: loops

**Symptom:** ours copies a loop body four (or 5 to 10) times, with a `cmp count, 4; jl` ahead of it and a leftover
loop after it, where the original runs one copy; or the reverse. It often appears after rewriting how an element's
address is written (`&a[i * 2 + 1]` as `p + 1`, `&p[1]` or a second pointer local).

**Rule (read in C2 13.00.9466, `lur.c`, and checked with a hook on tiny cases):** the unroller runs inside the global
optimiser, BEFORE the loop optimiser (the routine earlier notes called `loop_unroll`, 1074650f, is the loop optimiser's
induction-variable rewrite, not the unroller). It looks only at innermost loops whose step is +1 or -1. A loop is NOT
unrolled when any of these holds:

1. It stores a constant (or a value that doesn't change in the loop) to an element whose address is computed straight
   from the loop counter: `a[i] = 1.0f`, `p[i] = 0`, `&buf[i * 2 + 1]` passed to a setter macro. An address taken
   through a pointer local assigned in the loop (`T *v = &buf[i]; v->u = 1.0f`) or built from one (`v + 1`) doesn't
   count, because the chain from the address back to the counter has to be adds and multiplies only.
2. The body has a call (or one of a few other instruction kinds the routine refuses, not decoded), or 16 or more
   blocks.
3. The number of memory loads through a register equals the number of such stores, or it has stores but no loads, in
   the intermediate code before strength reduction (so a load that cl reuses counts once; each statement's own store
   counts once).
4. Its trip count isn't a constant multiple of the factor and the body has no floating-point operation: integer loops
   are only unrolled when no leftover loop is needed.
5. It has no floating-point operation and more than 50 intermediate instructions, unless the trip count is a constant
   that 4 or 5 divides.

Otherwise the factor is: for a constant trip count, its largest divisor from 10 down to 2 (12 trips: 6), and 8 when
none divides it; for an unknown trip count, 4, with a leftover loop. Tiny cases (`a[i]` stores of `1.0f`, `p[i]`, a
pointer local, an integer loop with 12, 11 and n trips, a call, a float loop with 11 and n trips) all followed it.

**Try:** to stop an unwanted unroll, look for a constant store in the original's body (a texture coordinate, a flag, a
zero) and write its address with the index (`&array[i]`) rather than through a pointer local; the original's text often
has one, and a pointer form loses it. To get an unroll, take such a store's address through a pointer. `CSkidmarks::Render`
(720640) shows the trap: Android's second vertex `&m_3d[Point * 2 + 1]` is what keeps the loop rolled (its
`RwIm3DVertexSetU(..., 1.0f)`), and every form that gives the original's latch order through a pointer loses it.

**Tools:** `/home/owner/.cache/gtasa-pc/ida/unroll/kit/unhook.py <wt> install|restore` patches the worktree's logging
C2 only and prints a `lurcount` line per counted loop (blocks, instructions, float operations, memory loads and stores,
trip count), a `lurdesc` line with the verdict and factor, a `lurld` line for each store that keeps a loop rolled and a
`lurdo` line with the final status (1 unrolled, 15 kept by a constant store, 16 integer loop with a leftover, 18 or 19
refused by the body). Run hooked compiles one at a time and restore after.

**2026-11-25 (unr2, #2732):** both gates read exactly, and `CSkidmarks::Render` now stays rolled with every setter
through its one `vert` because of rule 3 (loads equal stores): see [11-25-1722](2026-11-25-1722-a-float-loop-with-as-many-indirect-loads-as-stores-stays-rolled-so-a-bound-read-through-the-pointer-can-replace-an-indexed-constant-store.md).
