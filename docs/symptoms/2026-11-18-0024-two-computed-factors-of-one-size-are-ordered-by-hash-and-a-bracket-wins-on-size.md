# Two computed factors of one size are ordered by their hashes, and a bracket wins on size

Family: floats

**Symptom:** a product of two bracketed factors, `(1.0f + a * Call()) * (g * p->m)`, where cl loads `g` and `p->m`
first and swaps the left factor in with an `fxch` (`fld [g]; fmul [p+54h]; fxch st(1); fmul [a]; fadd 1.0; fmulp`),
and the original computes the left factor first (`fmul [a]; fadd 1.0; fld [g]; fmul [p+54h]; fmulp`). Swapping the
factors, the terms, a local for either factor, or the call first changes nothing. In CGrassRenderer::DrawTriPlants
(5dad00) it was the last 3 masked lines.

**What decides it:** the last `commute` line for the product. Both factors are `paren`s of high word `105`, so the
low word decides: the right `(paren (mul [(add tv724 #84)+0] ?m_windBending$37))` hashes `bf65`, the left `(paren (add
(mul _num$364 _variationBend$204) #1.0))` `60fd`. That is `tv*64 + 0a65h` against `num*32 + vb*64 + 7dh`, so for the
left to win with these other numbers the pointer's tv would have to be 983..1023 or 0..345 mod 1024 (it is 724), a
shift of hundreds of nodes. In the earlier sorts the left was bigger (`106`), as the inline's `(paren _num)` hadn't been
copied away yet. A bracket round `a * Call()` puts a `paren` back, the left factor is `106` in the last sort too, and it
is computed first: the function matched (FAKEMATCH #3136, libGTASA's columns have no such bracket).

**Try:** when two computed operands come out the wrong way round, compare the high words before the hashes. If they tie
and the hashes are far apart, a renumbering won't reach it, and one more node on the side the original computes first
will; tag it unless the rows show it.
