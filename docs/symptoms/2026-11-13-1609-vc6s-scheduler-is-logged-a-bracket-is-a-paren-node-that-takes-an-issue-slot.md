# VC6's scheduler is logged: a bracket is a `paren` node that takes an issue slot

Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.

Family: tools

**Symptom:** a RenderWare function (VC6, `/G5`) has its x87 instructions right and its integer ones a place or two off
among them, and docs/symptoms/2026-11-13-1532-vc6-schedules-in-regions-of-81-nodes-* says it's a node count, measured
with dummy statements because VC6's scheduler had no log.

**Try:** `tools/logging-cl.py --vc6 ... /d2Fgout.log file.c` now writes cl 13's `sched`, `sched region`, `sched node` and
`sched cycle` lines for VC6 too (docs/decompiling.md#vc6s-scheduler). What they show: a region is node 0 and 81 more;
the nodes that emit nothing are printed `#611 paren` (the front end's bracket, a float cast or a one-use float local's
value), and each takes an issue slot and delays what depends on it by a cycle (`g = (a[0] * b) + a[1];` issues its
`fadd` in cycle 6, without the bracket in 5). In `RwMatrixRotateOneMinusCosineSine` (7f1d00) the first region ends at
`fld ST(2)` after `mRotate.right.y`'s store, with 29 `paren` nodes in it. Not every bracket is one: `(a[1])` as `fadd`'s
memory operand is a node nothing waits for, `(a[0])` as `fmul`'s and `((b))` aren't. Count them in the log, not in the
source.
