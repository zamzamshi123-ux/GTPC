# VC6 folds a loop guard that an earlier test already decides, but not a counting-up for's guard

Family: loops

**Symptom:** a VC6 (RenderWare) loop whose count was tested earlier comes out with or without a `test reg, reg; jbe`
guard depending only on how the loop header is spelled, and the guard (or its absence) also moves register
allocation far from the loop. In `rxD3D9SubmitNode` (80e270), numVertices is tested `> 0` near the top, and the copy
loops run over `i = numVertices`.

**What VC6 does:**

- `do { ... } while (--i);`, `for (i = numVertices; i > 0; i--)`, `for (...; i != 0; i--)`, `while (i-- > 0)`, and a
  do-while inside `if (i)` or `if (numVertices > 0)` all compile to the same bytes with no guard. VC6 folds the guard,
  because the dominating `numVertices > 0` test already decides it.
- `for (i = 0; i < numVertices; i++)` keeps its guard (`test edi, edi; jbe`), even with the body unchanged (walking
  pointers, no index). The loop is still turned into a down-counting `dec; jne` loop, but the guard is emitted.
- The kept guard's block and edge change VC6's split pieces for unrelated variables. VC6 builds a piece from blocks
  where the value is in a register on some path in and is read later on some path out (C2 107448ef), so the CFG
  matters as well as the uses. In 80e270, one such guard took the draft from 226 to 99 lines off the SDK object,
  because the pool vertices' entry def lost its piece.

**Try:** when the original has no guard, the count-down spellings and an `if` round a do-while are interchangeable,
so they can't choose a form. When it has one, only the count-up `for` gives it. Don't read a register difference far
from a loop as unrelated to the loop's header: compare the colour log's pieces (helpers/rwcol/colourlog/cl.py).
