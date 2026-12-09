# Locals can't change the gap between two statements' inline temporaries

Folded into docs/decompiling.md#operand-order on 2026-11-15.

Family: floats

**Symptom:** two `v += GetPosition()`-style statements, each with its x term loaded the wrong way round, and dummy-local
probes fix one or the other but never both (512b10 Process_AttachedCam: 1 int fixes the first sum, 5 the second).

**Try:** read the commute log's numbers first. Every local is numbered ahead of all of a function's temporaries, even a
local declared between the two statements, and the pool ends (31 then 288 for temporaries, or 256 and up after locals that
overflowed) keep the step +1 mod 8. So the gap between the two statements' temporaries mod 8 is fixed by the code between
them, and only a different count of temporaries there can change it. In 512b10 operator+='s `this` temporaries are 4
apart and the original needs them 0 mod 8 apart. A reference local for an inline's object (`CMatrix &mat =
p->GetMatrix();`) takes that inline's `this` temporary out of the count. Note: when a pair crosses the pool's end, the
`this` temporary gets 31 and the argument gets 288, so it's still numbered first.
