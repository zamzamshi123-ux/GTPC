# 2026-11-19: fm2, CRope::UpdateWeightInRope's DistBetweenLinks at the DWARF's scope in all three loops (#2514)

**Done.** `CRope::UpdateWeightInRope` (5561b0, Ropes.cpp) declares `float DistBetweenLinks;` next to `OldCoors` in each
of its three loops, where libGTASA's DWARF has the three locals (Ropes.cpp:329, 347, 361, in the loop's block beside
`OldCoors`), and assigns it inside the `if` just before the divisor. The function matches and the whole file still does
(#454's and #2739's `CRope::Update` included). FAKEMATCH #2514's last site is gone, so the issue closes.

**Learned.**
- The original works the link length out twice in every loop: one `fsqrt` for the test, another for the divisor
  (`fcomp [esi+30ch]`, then `fdivr [esi+30ch]`). That's why Android's single `DistBetweenLinks` tested in the `if` is
  69 instructions off: PC's text tested a fresh `Magnitude()` and only the divisor read the local.
- The old form had the local in the first loop only, declared inside the `if`. Declared there in all three loops it
  matches too, and so does the DWARF's scope (beside `OldCoors`, assigned in the `if`). The DWARF's scope is the one
  kept.

**Decided.** The DWARF's scope over the in-`if` declaration: both give the bytes, and the DWARF backs the scope.
