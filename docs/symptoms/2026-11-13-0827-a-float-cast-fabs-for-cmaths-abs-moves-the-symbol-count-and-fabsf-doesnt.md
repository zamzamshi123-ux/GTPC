# `(float)fabs(x)` for `CMaths::Abs(x)` moves C2's symbol count, `fabsf(x)` doesn't: a probe for a count mod 8

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** one term of a dot product has its factors the other way round (`fld [esi + 44h] / fmul [eax + 10h]` for
the original's `fld [eax + 10h] / fmul [esi + 44h]`) and both factors are read through pointers. The `commute` line
ranks them `1.8008` against `1.6008`: for a value read through a pointer only the pointer's symbol number mod 8
counts, so of two arguments numbered n and n + 1 the lower goes first only when n is 7 mod 8. In
`CVehicle::ProcessBoatControl` (6dbce0), the Skimmer's forward speed, the two were `$1268` and `$1267`: 4 symbols
(mod 8) more or fewer ahead of that line.

**Try:** measure the count with `(float)fabs(x)` in place of `CMaths::Abs(x)` at sites ahead of the line: one site and
two sites (either pair) didn't match and four did, which fits one symbol each (three wasn't tried), where `fabsf(x)`
at the same four doesn't move it, and
`fabs(x)` uncast does but turns a float compare into a double one. Here the four are the function's own move-speed
tests, which is what was accepted, as a FAKEMATCH (#2189): no natural form with the same count was found (Android's
`GetModelIndex()` for `m_nModelIndex`, `m_pPedIntelligence` for its getter, and `fabs` on the pair compared with a
double literal didn't move it, alone or together). The same swap at all ten `CMaths::Abs` of the function broke
later sums, so it's a probe for one line's count and not `CMaths::Abs`'s definition.
