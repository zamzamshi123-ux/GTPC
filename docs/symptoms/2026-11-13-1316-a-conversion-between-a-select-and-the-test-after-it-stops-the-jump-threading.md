# A conversion between a float select and the test after it stops the jump threading

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** a clamp between two constants, `MAX(MIN(x, 3.0f), 0.00001f)`: the original joins MIN's two arms on the x87
stack and tests the result once, and the draft has no join: the block log has `retarget known jmp@... ` for the arm
that loads the constant, as cl knows 3.0f isn't under 0.00001f and sends that arm straight to its store, so the tail
comes out twice. `CTimer::UpdateVariables` (5618d0), 34 bytes: the original's `fld x` / `fld 3.0f`, `fst [esp + 8]`,
`fcomp 0.00001f`, then `mov [ms_fTimeStep], imm` or `mov eax, [esp + 8]; mov [ms_fTimeStep], eax`.

**Try:** this is what was measured, not a fix. Every float-only form threads the constant arm: a local, the parameter,
`CMaths::Min`, an `if` for MIN, a `(float)` cast or brackets round MIN, templates taking const references. The integer
copy from the slot (2026-11-13-0813) says the second step stored `ms_fTimeStep` in each arm, as Android's MAX or an
if and else do, not `SetTimeStep`'s one store: a local set by MIN and such an if/else is 26 bytes. The threading stops
only when a conversion sits between the join and the test: with a double `3.0` in MIN (`float t = MIN(x, 3.0);`) there's
one join and one compare, as in the original (25 bytes; 22 with an inline `double Min(double, double)`), but the constant
is then read as a qword, and the result stays on the x87 stack instead of being stored with `fst`. So the original had
something between the select and the test that cl couldn't see a constant through, and it wasn't a double literal.
