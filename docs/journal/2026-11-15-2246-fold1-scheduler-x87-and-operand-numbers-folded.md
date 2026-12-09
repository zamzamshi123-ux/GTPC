# 2026-11-15: fold1, the scheduler's, the x87 stack's and operand order's numbering readings folded by hand

**Done:** 35 long write-ups of 2026-11-11 to 2026-11-15 folded into decompiling.md as prose, each linking its file,
which keeps a `Folded into` line.

- **The scheduler** (7): the exact pick rule of 2251 (jumps end regions, calls are barriers, `succs` counts every
  aliasing edge, one integer-or-`#615` node and one x87 node a cycle, unit counts and latencies), replacing the old
  "two nodes a cycle" wording as the summary under it; a load's alias successors to the region's end (1533), a cut one
  node off found by replay (2354), loop pointer steps tying (1035), integer instructions across an `fmul` (1230, 1636),
  and a call's pushes moving with code before the previous call (1637).
- **The x87 stack** (3): the weights, two per def (0619), the latch copy order (0343), and `fst` only with nothing
  between the store and the reload (0317).
- **Floats** in "Statements the asm shows" (5): an inverse written at each use (1525), a float abs (1526), constant
  chains that fold, where 1544 corrects 1921's "still a workaround" for 5e3e90, and `k - ftol(x * -c)` (0459).
- New **Where the numbers come from** under operand order (20): the front end's `$T`s and field numbers, the
  inliner's kept parameters and return temporaries, the `KeepIt` probe, VC6's parameter ranges, C2's late temporaries
  as value numbers and how brackets, loops and dead blocks move them, a draft's own reads (1956, noting 0845's
  correction of its `/FI` measurement), brackets the rows allow, free orders the columns decide, and calls in sums.

**Next:** the stack frame and locals files, loops, the inliner and calls, count-fragile functions, the debug info and
tools, then whatever 2026-11-07 to 2026-11-12 long files remain, then the link pass.
