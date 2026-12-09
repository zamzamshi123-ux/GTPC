# What a pad's unused local costs, and which zero-code constructs cost the same

Family: locals

**Symptom:** a function matches only with N unused `int32 nUnused = 0;` locals (the FAKEMATCH pads of #2371, #2345,
#2351, #2101, #2104, #1153, #1328, #2518, #3014), and you want to know what in the original could have taken their
place without code.

**Try:** count with the two numberings a declaration touches, measured on toys with the logging compiler (crA,
`V3 *p = one(); /*Y*/ V3 *q = two(); return Inner(*p, *q);`: the count is q's C2 number less p's less one, read from
`_q$$N` in the `commute` lines; C1's from the `$T<n>` of a later temporary in the listing):

| at Y | C2 locals number | C1 serial | code |
|---|---|---|---|
| `int d = 0;`, `float d = 0.0f;`, `int d = gi;`, `int d; d = 0;` | 1 | 1 | none |
| `int d;` that nothing touches | 0 | 1 | none |
| `{ int d = 0; }` | 1 | 1 | none |
| `if (0) { int d = gi; use(d); }` | 1 | 2 | none |
| `bool b = false; if (b) use(1);` | 1 | 2 | none |
| `const int k = 5;` unused; `const float k = 5.0f; usef(k);` | 1 | 1 | none / the literal's |
| `CV v;`, `CV v(1.0f, 2.0f, 3.0f);` (inline constructors) | 2 | 1 | none |
| `CV(1.0f, 2.0f, 3.0f);` as a statement | 1 | 2 | none |
| `static int s = 0;` | 0 | 3 | none |
| label, local `typedef` or `enum`, string literal, `sizeof`, `gi;`, `p->x;`, `(void)gi;` | 0 | 0-3 | none |
| an inline call (`use(Add1(gi))`, a callee with a local) | 0 for the caller's locals | 3 | yes |

C2's number is the "locals count" the pads tune; it's given at a symbol's first reference, and named locals come
before every front-end `$T` wherever they're declared (PreRender's `fAveWheelZ`, declared 400 lines after line 1053, is
`$791`, that line's `$T` `$1302`). Inlined callees' symbols are numbered while inlining, after all of these, so they
move later inline temporaries but never the caller's named locals. C1's serial only matters through the mod-64
constant buckets (docs/decompiling.md#symbol-numbers; crB's #3525 measures that unit-level release order), which is
a different mechanism: the function-level pads measured here move C2's numbers, seen in the commute ranks
(PreRender); #1328's shows up only in the order of the frame's slot list, period 4, which wasn't traced further. So the code-less forms that can stand in for a pad's locals,
one for one, are a block-scoped or dead-flag local, a local in an `if (0)` block, a `const` local and a statement
temporary; a class local built by an inline constructor counts two; statics, typedefs, enums, labels and literals count
nothing. Each of those is just as invented as the pad unless libGTASA's DWARF or Android's text shows it: for the
twelve pads above the DWARF declares no local our text lacks (PreRender's eight `SKIRT_*` constants are statics: no
location, no const_value, and the exe reads them from .data), so none was replaced. Periods: a value read through a
pointer variable or a `$T` ranks `8 + 256 * (n * 32)` in 16 bits, so only `n mod 8` survives (toy: `fld [esi]` at
every pad count 0-17 except 6 and 14, where q is `$8`/`$16`); through one of C2's temporaries `n * 64`, so `n mod 4`.

A used local whose every value cl folds counts too. `CCam::LookBehind` (520690, cam #3691): libGTASA's DWARF has
`DistanceInFront` (1418, holding 0.25 then 2.3) and the unused `TestTarget` and `TempSource` CVectors (1466, 1468).
The two CVectors alone turn the ground normal's `DotProduct` operands round further down (crJ's commute, 2 bytes at
+541). With `float DistanceInFront = 0.25f;` and its uses in the three arms as well (Camera.cpp:14885-14912 on dcbe32250), cl folds
every use to its constant, and the function matches. So the folded local's C2 numbers are
what put the commute back, and it pays for the two CVectors. In the bike arm PC multiplies by a 2.3 constant where
Android reads its static `gDistanceInFront` (an RV note there).
