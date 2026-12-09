# A product worked out first and kept on the x87 stack under the next statements is used twice: `MIN`, the macro

Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.

Family: floats

**Symptom:** `fDiffMult = ts * RATE;` is followed by a few statements that build another float, and then
`fDiffMult = Min(1.0f, fDiffMult * fAltSpeed)`. The original works the first product out where it's written and keeps
it on the x87 stack under everything after it: the vector whose magnitude is taken next isn't consumed in place
(`fld st(2); fmul st(3)` for each square, then the root stored to a slot, three `fstp st(0)` and `fmul [slot]`). The
draft works the product out last, after the magnitude (`fsqrt` ... `fld ts; fmul RATE; fmulp`), and squares the
vector in place. No statement order, operand order or brackets move it. `CCam::Process_FollowCar_SA` (5245b0), the
beta swing: 3087 bytes by the count, six hunks by a sequence diff.

**Try:** write the clamp as the macro, `fDiffMult = MIN(1.0f, fDiffMult * fAltSpeed);`, where Android has
`CMaths::Min(1.0f, fDiffMult * fAltSpeed)`. The x87 allocator's log, with the inline function, has
`x87 memory id=164 _fDiffMult$ weight=0` among the function's ranges: a range with one definition and one use isn't
worth the stack, and C2 then works the product out at its only use. The macro names `fDiffMult * fAltSpeed` twice,
so the first value has two uses and is kept on the stack from where it's assigned. (The log with the macro wasn't
compared line by line; the code is what shows it.) The compare is the same instructions either way (`fld 1.0; fcomp
st(1); ...; fstp st(0); fld 1.0`), so a `Min` or `Max` that compiles inline can be the macro or the function, and
which one shows only in where its argument's operands are worked out. That took the function to 4 bytes.
