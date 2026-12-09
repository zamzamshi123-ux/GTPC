# An `xor` ahead of a 16-bit load goes with one scheduler node more in its block

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: order

**Symptom:** a block that starts by loading a 16-bit member has `xor edx, edx / mov dx, word ptr [...]` in the draft
where the original has only `mov dx, word ptr [...]` (two bytes, which shift the rest), and its first store is one
instruction late. No form of the statement itself (a 16-bit local holding the member, the index stepped in its own
statement, a `do`/`for`/`goto` shape for the loop it enters) removes the `xor`: they only move it to another register.

**Try:** count the block's nodes. In a small cl 13 test (`unsigned short t = cur, n; gi = nodes[t].len; gj = 5;
gk = 7; ... n = t + 1; if (n >= num) n = 0; return nodes[n].x;`) the `xor eax, eax` is there with two constant stores
after the load and gone with three or more. In `CTrain::ProcessControl` (6f86a0) one bracket pair more in the block,
either `CurrentDist = (pTrackNodes_T[CurrentNode].GetLengthFromStart());` at the rear loop's entry or the getter's own
body bracketed in train.h (`return (LengthFromStart / 3.0f);`, as GetCoorsX's already was), took the `xor` away and
put the `fild`'s store where the original has it: a bracket is a `#615` pseudo-instruction for the scheduler
(2026-11-13-0353), which counts as one more node though it emits nothing. So the original has a paren node (a bracket,
a named single-use float, an inline helper's bracketed return) in that block that the draft lacks.
