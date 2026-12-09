# The inline weight divides by seven in cold blocks, and `early` is the cost less fixed bonuses

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** decompiling.md's `weighted = (early * 1e8 / frequency + 2 * early) / 3` gives the wrong frequency for a
block colder than the function's top (the table's 0.7 for one `if` is really 0.5, 0.45 for two is 0.25), and a
`static` callee's `weighted` at the top level isn't its `early`.

**Try:** use C2's own formulas (`inl_score_site` 10771671, `inl_arg_bonus` 10771831 in `ida/inl/C2.DLL.i64`):
- `c` = the callee's `cost78`, less 1, less each argument's bonus (5 for a constant or an address, such as a local's
  address or the hidden return slot; 2 for any other value copied in; 0 for one the call's IL doesn't copy), less 3 when
  the result is compared with a constant, less 10 when the callee itself calls nothing. A call's result as an argument is
  a value (2), where a named local passed by reference is an address (5): that's #2053's "a call as argument costs 3
  more". So `early` takes only the values those sums give: `operator-` (cost 37, no calls, hidden return slot) is 11 with
  two addresses and 14 with one call result, never 13.
- `early` is `c` for a function with external linkage. For a `static` one, it's `c - c / (2 * sites)`, or `c / 3` with one
  site in the file (static `g` with cost 86 and three sites: `c` 73, early 61).
- `weighted` is worked out from `c`, not `early`, with `f` the call block's frequency against the function's top:
  `(6 * c + c / f) / 7` when `f` is at most 1, `(2 * c + c / f) / 3` when it's more. At the top it's `c`, under one `if`
  `8/7 c`, and at most `2/3 c` however hot.
- The verdict: under `/O2`, `early < inlS + 5` (14) inlines whatever the weight, then `weighted < inlT` (74). Over the
  limit, a callee whose `c` is over 450 isn't weighed (`weighted=-1`).
So to read a frequency off a log line, use `f = c / (7 * weighted - 6 * c)` when `weighted >= c` and `c / (3 * weighted -
2 * c)` below it, with `c = early` except for statics. Checked on scratch callees with the block-frequency hook
(2026-11-14-1115).
