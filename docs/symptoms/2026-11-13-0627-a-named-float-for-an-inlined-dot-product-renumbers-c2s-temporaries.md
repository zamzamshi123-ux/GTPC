# A named float for an inlined dot product renumbers C2's temporaries, which decides a loop's dot product order

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** with every mnemonic of a function the original's, the dot products in its loops that read a vector through
a strength-reduced pointer (`fld [esp+54h] / fmul [ecx]`) sum their terms in another order (z, x, y for y, x, z), and
no count of `int zzN = 0;` probes changes them, while the same probes do fix every other operand order at some counts
(3, 4, 35 and 36 in `CPedGeometryAnalyser::ComputeRouteRoundEntityBoundingBox`, 5f3dd0).

**Try:** the two are separate counts. The probes move the numbers of the locals' pool; the loop's terms are ranked from
C2's own temporaries (`tv<n>` in the logging compiler's `commute` lines), whose pointers hash by their number modulo 4
(docs/decompiling.md, operand order), and probes don't renumber those. Work out from the last `commute ... add` line of
the sum which shift gives the original's order (here every `tv` from the first loop's on one higher: tv4384, tv4424 and
tv4428 as 4385, 4425 and 4429 give z, y, x in the first loop and y, x, z in the second), then list the `tv` numbers of
a few variants to see what moves them (scratch `tvs.py`: the sorted `tv` numbers in the function's `commute` lines).
Measured there: `return x == 1 ? 1 : 2;` against `return x;` is one more; a named local for an inlined float result
(`const float fDir = DotProduct(v1 - v0, forward); if (fDir < 0.0f)` for the test written directly) one more, and the
same for `w.Magnitude()` or a dot product of a temporary difference three more; two `int` locals holding inlined calls'
results, removed, one fewer; locals for calls that aren't inlined, ternaries assigned to an existing variable, `if`
chains for nested ternaries and Android's against the draft's operand order in a sum, none. A named float also counts as
a valued local, so it moves both counts at once: the function matched with `fDir` in one of its two twin loops and two
named `int`s for calls that aren't inlined (FAKEMATCH #2151, as nothing says which locals the original had). A valued
local inside a same-file inline that the function expands three times counted three.
