# Registers are allocated before identical tails are merged: a duplicated tail moves priorities, not code

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: registers

**Symptom (VC6, the same in cl 13):** a register-only draft where the per-block priorities (`ida/vc6r/kit/prio.py`)
show the range that should win short by a few points, and every form that changes the blocks' contents changes the
code too. The original's code has one shared tail (a return sequence, a pointer step after a switch) that several
paths jump into.

**Why:** C2 colours the ranges first and cross-jumps identical tails afterwards (the jump optimiser, symptom
2026-11-14-2316). So a source that writes the tail out in each path (an early return repeating the common statements,
a step inside each switch case) compiles to the same instructions after the merge, but before it each copy is a block
of its own whose ranges count: a range referenced in the copy gains `w * n * cost` there, and a range only live
through the copies loses `w * n` in each.

**Try:** where the shared tail sits after a join, write it out in each path that reaches it:
- 75eed0 `_rpD3D9GetVertexShader`: the cache hit as its own early return (`lastUsed`, `*dispatch`, `return shader`)
  and the same three statements after the found arm's `LastVertexShaderDesc = &VertexShaderCache[index]`, instead of
  one tail under `if (index >= 0)`. The found arm's block now also holds the tail's load (n 2 -> 3): index 72 -> 76
  against low's 74, and it takes esi as the original's does.
- 81ea70 / 81edc0 `_rwD3D9DecompressDXT3`/`DXT5`: `*pImPos++ = *col_n;` in each case instead of `pImPos++` after
  the switch. The inner texel counter, live through the four case blocks, falls from 16 to -144 and the row counter
  only from -24 to -88, so the row counter is coloured first. The switch's never-taken default must step the pointer
  too (`default: pImPos++; break;`): the original's `ja` lands on the merged step, and `default: break;` lands after it.

Check the merged result with the jump target of every path into the tail (a default's `ja`, a hit's `je`): each must
land where the original's does.
