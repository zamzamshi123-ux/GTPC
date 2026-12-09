# a cast's place inside a sum, pinned by libGTASA's columns, can give the late numbering a dead block stood in for

Family: order

**Symptom:** an expression's operands come out in the wrong order, and the function matches only with an invented dead
block (`bool bDebug = false; if (bDebug) { ... }`) whose IL moves C2's late temporaries. No code-neutral form found by
modelling the temporary pools reaches the same numbers. `CCarCtrl::UpdateCarOnRails` (436540, FAKEMATCH #2730) needed
about 95 dead IL statements. Without them, DirVec2's wobble sums take the link first where the original takes
`RandomSeed` first (91 bytes at +23f).

**Try:** fit the wrong-order expression itself to libGTASA's columns, token by token, with Android's r15c clang (fm's
acc.sh). On the wobble x lines (libGTASA carctrl.cpp 3061/3063), the `+` sits 49 columns before the `&` and 21 after
RandomSeed's load. The cast on the sum, `((Int32)((pVehicle->RandomSeed + ...GetIndex()) & 7) - 3)`, gives 42 and 21.
The cast on the index, `(((pVehicle->RandomSeed + (Int32)...GetIndex()) & 7) - 3)`, gives 49 and 21. clang's code is
the same for both, which is why Android's byte-matched text kept the other spelling. Two columns before the load are
still unexplained. The y lines' `&` sits two columns later by the same amount: aud64 found it is the one two-character
shift of every row after the conversion column, on the x and y lines alike, and checked the new cast's values
exhaustively ([11-26-0033](2026-11-26-0033-check-a-cast-moved-to-fit-libgtasas-columns-by-running-every-operand-value-through-both-forms.md)). Under cl 13 the cast on the
index, with the block removed, matches the whole of carctrl.cpp. With the block kept, it no longer matches. So the
dead block stood in for where the int conversion sits in the tree, not for missing code (r4b, 2026-11-25).
