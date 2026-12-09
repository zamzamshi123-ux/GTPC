# A statement after an if/else, written in both arms, stays out of the loop test

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: order

**Symptom:** at the end of a loop body, the original finishes `p->m_nCount += 3;` (load, add, store) and only then
loads the index for `i++` and the compare, reusing eax. In ours, the scheduler mixes the add into the loop test
(`mov edi, [esi+0Ch]; mov eax, [i]; mov ecx, [n]; add edi, 3; inc eax; cmp; mov [esi+0Ch], edi`). That needs a register
of its own.

**Try:** write the statement at the end of both arms of the if/else before it. The jump optimiser merges the identical
tails, so the code is the same size. The add then ends a block that jumps to the latch, and it's no longer scheduled
with the test. In sub_70fae0 (70fae0) and someShittyCrash_afterCarBlownUp (710310), `pObject->m_nNumVertices += 3;` went
into the facing and non-facing arms (24 -> 0 and 16 -> 0 bytes, with the stores' order fixed by declaring
numTriangles before pEdges and the point pointers before numPoints).
