# An edge into a loop that is alive at 107355ee changes the loop's code, and one added later can't move a block

Family: flow

**Symptom:** a block sits where the original has it only if some edge existed in cl 13's IL for a while and was gone in
the final code (an edge from outside into a loop, so the loop pass keeps a block in the loop's span), and you want to
know when that edge could have existed.

**Try:** add the edge inside C2 and remove it at a chosen pass, then compare the result with the original. hd18's scratch
copy of hd11's logging C2.DLL (`scratchpad/hd18/c2/hook.py`) hooks ten calls of the back end, driven by environment
variables that wine passes on. The source has a probe that does nothing, `if (*(volatile bool *)&g) goto J;` under `#line
60000`, with J the function's end. `HD18_INJAT=<site>` and `HD18_INJ=<label number>` retarget the probe's goto side to
that label (C2's own `10707aa3`). `HD18_DROPAT=<site>` deletes the probe at a site (`10753d80`, with its jcc to the other
side made a `jmp`). The sites are before `1070cd80` in 107686ba, before the reverse postorder, before 107355ee, 1072d87e,
1071c3bd and 1071c796, and before `1075632d(0)`, `1075632d(1)`, `10761e35` and `107612a8`. Calling `1070cd80` (the flow
graph again) from a hook worked before the reverse postorder. It was an internal compiler error before 107355ee, before
1071c796 and in 1071c3bd after the loop pass. So the probe can't be deleted at the IL stage before 107355ee: without the
call the stale flow graph crashes too. Deleting it before 1071c3bd works, since 1071c3bd starts with `1070cd80`.

With a probe that goes nowhere, the function comes out as the draft whatever the drop site, so the probe is clean. In
`CRoadBlocks::GenerateRoadBlocks` (4629e0), these were the results of an edge from the else store into the node loop.
The 17 labels tried were the loop test, the latch, the body's top, every arm and join, and the paired search:
- **Alive at 107355ee:** the loop's code changes. `(Batch + 1) * 325 / 16` is no longer hoisted, the test's sense flips,
  and only 8 to 15 of the 49 blocks pair. This happened with the edge in the source (8 sources x 18 targets, dropped at
  `1075632d(1)` or before 1071c3bd), added before the optimiser's flow graph, before the reverse postorder (22 labels) or
  before 107355ee.
- **Added after 107355ee** (before 1072d87e or before 1071c3bd), dropped before either jump optimiser or the late layout
  pass: the bodies are intact (48 of 49 paired), registers too, though the edge was there through register allocation.
  But the order is the draft's (5 out) or one worse, for every label. The reverse postorder was already taken, and the
  loop passes never move a block into a span.
- **Into the then part ahead of the loop** (Batch's block), alive at the reverse postorder: the bodies stay, and the
  store is laid before that block (`0 1 2 3 19 4 5 ...`).
- **From the Width arm's end to the store** (an exit, probe in the source): the bodies stay, and the store is still last.
  The outer tests' `je` reaches it first in the target-first walk.

So no single edge from the else path into the loop, with any lifetime, gives the original's layout under cl 13. An edge
that places the chain has to be there at the reverse postorder. One that keeps the chain in the span has to be there at
the loop passes. One that leaves the loop's code alone must be gone by 107355ee. These can't all hold, unless the loop is
one the loop pass leaves alone (flag 4: function `+84h` bit 40000h or symbol `+20h` bit 1000h, docs/symptoms/2026-11-17-2202-*).
