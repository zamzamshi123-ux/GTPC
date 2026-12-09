# 2026-11-20: placecouple: where cl 13's inline cap lives, and why only `__forceinline` gets past it (#2536)

**Done.** The maintainer asked whether anything other than `__forceinline` gets cl 13.00.9466 to inline
`CPopulation::PlaceCouple` into `AddToPopulation`. Nothing does. The proof is from C2.DLL's code and the logging
compiler, written up in docs/symptoms/2026-11-20-2324-cl13s-inline-cap-is-an-immediate-450-in-c2-*. Docs only: the
keyword and its FAKEMATCH tag stay.

- **Where the cap is.** `inl_score_site` (`10771671`) runs `cmp esi, 1C2h; jg refuse` at `10771718`. That's 450 as an
  immediate operand. `esi` is the callee's compiled cost78, less the argument bonuses, less `inlnobr` (10) for a
  callee that calls nothing, plus a term for a very big caller. Only `/Ot` against `/Os` and one site flag choose this
  branch; the other branch needs a cost under 9. The site frequency, inlS and inlT are read only after the cap.
- **What gets past it.** The site predicate `107715e6` says "inline" without scoring in two cases only: flags64 bit
  0x2000, which only `__forceinline` sets (every other keyword, linkage and form was checked), or a callee with no
  compiled body yet, which happens only in a call cycle. PlaceCouple has no cycle (the in-file call graph from the log),
  and its line shows its compiled cost.
- **Angles the maintainer asked about.** All were measured on scratch files and Population.cpp:
  - Cost source: with every PlaceCouple helper left as a call the cost is 1203, against 1190 with them inlined.
    Android's text without the keyword is 1190 and refused.
  - Every `/d2inl*` switch in C2's option table: only `inlnobr` comes before the cap, and only for leaf callees.
  - `/O1 /Os /Ot /Ox /Og /Ob1 /Ob2 /G5 /G6 /G7 /GB /Gr /Gz /Oa /Ow /GF /arch:SSE2`, `inline_depth(255)`,
    `inline_recursion(on)`, `auto_inline(on)` and `optimize("t", on)`: nothing changes the refusal.
  - `/GL`: its objects are IL with no code, and the `-Gil` path reaches the same `cmp`.
  - 613d60's out-of-line copy is emitted for a forced external function too.
- Scratch (not committed): scratchpad/placecouple/ (`c2dis.py`, `t/gen.py` and `t/run.sh` for the scratch callees,
  `swap.py` for Android's body, `gl/gltest.py`).

**Next:** nothing for #2536. It stays open as the tag's cleanup issue, with no natural form possible under this
compiler.
