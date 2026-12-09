# Statements read off x87 code: which operand a clamp compares, a `-1.0f` product, a default overwritten

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.

Family: floats

**Symptom:** a long float function with Android's text has the right calls and constants, and hundreds of aligned
lines of difference that look like scheduling and operand order. `CVehicle::FlyingControl` (6d85f0, 10512 bytes): 1194
lines of an aligned `try-func --diff`, 817 with the stack offsets masked once the first was in (align.py's `s` mode, the one to read for
statements).

**Try:** read these off the original before anything else; each was one statement, and together they took the masked
diff to 163 lines:

- `fld k / fcomp st(1)` after the value is the clamp with the constant as the macro's first argument (`MIN(0.0f, x)`,
  `MAX(0.0f, x)`, `MAX(-LIMIT, x)`); `fcom [k]` on the value is the constant second. `test ah, 5 / jp` against
  `test ah, 41h / jne` then says MIN or MAX;
- `fmul [-1.0]` after a dot product is `-1.0f * DotProduct(...)`; a unary minus gives `fchs`;
- `fld st(0) / fmulp st(1) / fmul [k] / fsubr [1.0]` is `1.0f - d * d * k` with the constant positive, where Android's
  `d * (d * -k) + 1.0f` gives `fld [-k] / fmul st(1) / fmulp / fadd [1.0]`;
- a float compare the draft makes twice in a row (`fld x / fcomp 0 / test ah, 41h / je` and the same again) is a term
  Android's condition has twice (`... || x > 0.0f` inside a flag's condition and again in `if (flag || x > 0.0f)`):
  the original has it once, and cl doesn't merge the two;
- `fld [k] / jne join` with the other arm overwriting is `float f = k; if (cond) { ...; f = ...; }`; `je else / fld
  [k] / jmp join` is the `if`/`else` with a store in each arm. The same for a vector zeroed once ahead of three `if`s
  (`mov [v.x], 0 / mov [v.y], 0 / mov [v.z], 0` together) against a store of 0 in each `else`;
- which side of an out-of-line `operator*` the vector is on shows in the pushes: `fstp [esp] / push &vec / push &result
  / call 40fec0` is `vec * f` (`CVector(0, 0, 1) * (0.5f - z)`), the float's slot under the vector's address;
- a second `call` to a pad getter where the draft keeps the first result is the getter written twice;
- `fld [m + 10h] / fmul [-1.0]` three times, then `fmul st(2)`-style products by a scalar and by m_fTurnMass, is
  `axis * -1.0f * scalar * m_fTurnMass` with the inline vector-by-float, where `-(scalar * axis * mass)` negates last.

What's left there is operand order inside products and three registers in a ring, both from C2's symbol numbers and
priorities (docs/decompiling.md#operand-order), not from statements that were read.
