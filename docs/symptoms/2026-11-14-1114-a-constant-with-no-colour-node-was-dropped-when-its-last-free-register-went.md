# A constant with no colour node was dropped when its last free register went to another range

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

Corrected 2026-11-15 (constreg): a dropped constant is split like a variable, not turned into immediates at once, and
the "weight of 3 or more" below is a give-back of the whole register after colouring; see the 2026-11-15-2150 and
2026-11-15-2145 files.

**Symptom:** a constant the original keeps in a callee-saved register is an immediate in ours, and the colour log has no
`node` line for it though its `constant` line has refs. Every constant with refs gets a live range and goes into the
sorted list like any other (it isn't deleted anywhere before colouring). Its range starts where C2 loads it, at the block
that dominates all its uses, and ends at its last use on each path, so its `prio` is mostly the `-w * n` of every block it
spans (see the 1113 file of this date): far below the variables', and lower the earlier its first use and the later its
last. Its `weight` is the number of uses with a memory operand, less 1. Whenever a pick hands back ranges to spill, C2
(`10722f3d`) unlinks every range still in the list whose free registers have all been taken by ranges coloured since,
without a log line, and spills it: a constant goes back to immediates, a variable is split and its pieces re-sorted with
new priorities. In 695090 the constant 1 (`prio=-107`, `weight=1`, only ebx left) is above the whole pNewSubTask
(`-140`), but once tv763 takes ebp pNewSubTask is split, its last piece comes back at `-99`, takes ebx, and the 1 is
dropped. Taking the loop's `i = 1` away ends the 1's range before the loop (`-92`), taking MakeAbortable's 1 away ends it
before the join (`-85`), and either way it beats `-99`. A constant also needs a positive weight, and in tiny cases one
that is the only range in a callee-saved register kept it only with a weight of 3 or more (weights 1 and 2 got ebx in the
log and immediates in the code: helpers/idareg/t/t2.cpp, t3.cpp).

**Try:** compare the constant's `prio` with that of whatever takes its register, as with any two ranges. It gains by
ending earlier (a last use moved up or dropped on a long path) or by starting later, and by fewer ranges referenced in the
blocks it spans; adding a use with no memory operand gains nothing. The extra hooks in helpers/idareg/hk.py log the
dropped ranges (`scan`), every range's priority when the list is built (`visit`) and each block's `w` and `n` (`blk`).
