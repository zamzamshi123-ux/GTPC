# Two loads the other way round at a region's start can be decided by where the block ends

Folded into docs/decompiling.md#the-scheduler on 2026-11-15.

Family: order

**Symptom:** in a capped block (more than 82 scheduler nodes) the first two instructions of the second region are two
loads in the other order, and the region's edge is already where the original's is, so no count of `#615` nodes can
fix it. `sub_45d060` (45d060, replay.cpp, a draft), 5 bytes: the original has `mov eax, [Right.z]` and then `mov ecx,
[TheCamera.m_cameraMatrix.tx]`, ours the camera's load first. Earlier passes had moved the edge by one and two nodes
(21, 8 and 13 bytes).

**Try:** first check that the edge can't be anywhere else: write the original's issue order as the log's node numbers
and look for the places where every lower number has been issued (here only after Right.y's load, which is ours, or
after tx's load). Then read the two `sched node` lines. A load's priority is `(height + succs) * 1024 + 32768`, and
`succs` counts every later store that may alias what it reads, up to the END of the region: tx is read from a global
and has the twelve stores through `pMatrix` after it (37 + 13), Right.z is a frame local with none (38 + 2), and a tie
goes to the earlier node, which is Right.z. So the original's order needs tx to have at most 3 successors: its region
ended inside or right after the three `pMatrix->pos` stores. Measured with `if (pFrame) { the at/up/right stores }`
after them: the second region is 11 nodes, both loads have 46080 and Right.z's goes first, as in the original (with
the test left in the code, so it's no match); those stores moved under a second `case` label of the switch and reached
by a `goto` give the same order.

What ends a block there and leaves no instruction wasn't found. Constant and known tests, dead bodies (an empty inline,
a dead store), `do {} while (0)`, a one-turn loop, an unused label, a `goto` to a block placed after the case and the
same arms under an `if` are all straightened before the scheduler runs: in the log every `merge`, `pull` and `copy`
line of a function comes before its `sched` lines, and only `order final` after them. A frame local doesn't gain
alias successors either, even with its address stored in a static pointer. So when the edge is right and the
priorities aren't, the question is where the original's block ended, not another node.
