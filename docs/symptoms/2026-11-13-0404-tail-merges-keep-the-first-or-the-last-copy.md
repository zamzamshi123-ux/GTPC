# Cross-jumping keeps the first or the last of a run of identical returns, never one in the middle

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** a function has several identical early returns (`if (...) return FALSE;` four times) and the original keeps
one in the middle: the earlier tests jump forward to it and the later ones back. `IsEnvirinmentMappingSupprted`
(5d8980) keeps its second copy. cl keeps the first or the last.

**Try:** read the block-layout log's `merge` lines before trying shapes. With separate `if (...) return X;` statements
the copies are merged by `merge tail` in the order of the epilogue label's list of jumps: when the function ends in a
top-level `return`, the list is newest first and the LAST copy is kept (`lines 23-23 ... kept jmp@25`); when the tail
sits inside an `else` (an `if/else` is the function's last statement), the jumps are moved onto that statement's end
label one at a time, which turns the list round, and the FIRST copy is kept (`... kept jmp@17`). With `||` tests or a
final `return X;` that falls into the epilogue, `merge sunk` keeps the copy before the epilogue label instead. 84
combinations of these shapes in 5d8980 gave only those three outcomes, so a middle copy needs something that adds that
copy's jump to the list last (a flag the optimiser threads did make a new block, `retarget known`, but `sunk` still
won), or a split into two lists. The same list order explains 4e7630's and 4b3fc0's fixes
(docs/symptoms/2026-11-13-0404-*).
