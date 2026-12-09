# 2026-11-15: VC6's loop-invariant hoisting read in C2 (vc6licm)

**Goal:** work out VC6 C2 9044's rule for hoisting loop-invariant expressions, and use it on 759790
TriStripStripTris. There VC6 hoists `preprocess ? 0 : 3` out of the pass loop, but rpworld.lib's object computes it
on every pass.

**Done:**
- Found the pass in a copy of C2.DLL (ida/vc6licm), starting from the assert file names (`globlopt.c`) and the
  `-Loop#` option (default 100). The per-loop optimiser (1074e90b, inner loops first) runs the hoisting on every
  block of every loop. Each tuple's decision is made in 10750af0, and 10750aba tells it whether the tuple's block
  dominates all the loop's exits. The 100-block limit gates only the induction-variable passes that come after.
- Checked the rule on 32 tiny cases and two loop-size series with the logging compiler (VC6, and cl 13 on 24 of them). The cases cover:
  operands that are parameters, globals, address-taken variables or volatile; calls and pointer stores in the loop;
  the select placed after an `if`, a `continue` arm, a `return` or a top-of-loop `break`; eight selects at once; and
  three nested loops.
- 759790: eight variants against the SDK object (helpers/rwworld's vrun.py, run serially).

**Learned:** the rule is in docs/symptoms/2026-11-15-0420-*. In short, there is no profitability test at all. An
expression stays in the loop only when:
- one of its variables can change in the loop;
- its block doesn't dominate every exit;
- it's written as an if/else, which is if-converted after this pass.

cl 13 gives the same verdict on 23 of 24 tiny cases. It differs only because it rotates `while (1) { if (c) break;
... }` before hoisting. No other RW draft's comment blames this pass: the "hoist" notes are about declaration
placement, scheduling, or the stepping of addresses in a loop (skind3d9instance's address-taken n).

**Decided:** 759790 is unchanged in code. Every form that keeps the select in the loop gives the original's select
code, but the constant 0 then loses its register (masked 69 -> 91-96). The select's own question is answered, and
what's left is the zero's range. The draft's comment says so.

**Next:** the zero range in 759790 with the if/else form in place: why the SDK's 0 still gets ecx from the bestSize
store down to the first edge count.
