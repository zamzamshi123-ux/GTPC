# A vector kept on the x87 stack across calls is the expression written at each use

Folded into docs/decompiling.md#floats on 2026-11-14.

Family: floats

**Symptom:** the original scales a vector once, keeps its components on the x87 stack for the rest of the function
(`fld st(2)`, `fld st(2)` after each call, the callee being defined above in the file and using no x87 register), and
reuses the vector's own stack slots for something else straight away. The draft, with Android's `Right = Right * 1.4f;`
ahead of the uses, keeps the scaled vector in memory, in new slots: `CClouds::RenderSkyPolys` (714650) had a 0x84 frame
against 0x64 and 2621 bytes off. A separate local for the scaled vector is no better (2600 bytes).

**Try:** write the expression at each use and drop the assignment: `Forward - Right * 1.4f`, `Right * 1.4f + Forward`.
cl's common subexpressions are then temporaries of its own, which the x87 allocator keeps on the stack, and the variable
is dead after its first use. The same function negates `Forward` once (three `fchs`) and adds it where Android has
`Right - Forward`: `-Forward + Right * 1.4f` in both arguments gave that, the frame and every slot. With both, each
stretch between two calls has the original's instructions, counted by kind; what's left there is their order
(`2026-11-13-0442-the-scheduler-works-in-regions-of-82-nodes-and-dropped-float-copies-count.md`).
