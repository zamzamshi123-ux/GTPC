# A bracket in one copy stops a sunk cross-jump at the bracketed instruction

Family: flow

**Symptom:** two tail copies are merged in the wrong order: cl's jump optimiser merges a long run of one arm into
another arm's copy (`merge sunk n=9` in the block log), where the original keeps that arm's first instructions and shares
only the end. In `CWorldScan::ScanWorld` (72cae0) the i == iHighestY arm's `jmp` comes first in the walk and takes its
whole `Floor(leftValue - leftDelta)` (`fld; fsub; sub esp, 8; fstp; call`) into the outer else's minus arm; the original
merges the outer else's two arms first and the i == iHighestY copy keeps its own `fld; fsub`, sharing from `sub esp, 8`
on (4 masked instructions). Gotos, debug readers, arm orders, `?:` and locals for the argument all left `n=9`.

**Try:** redundant brackets round the float expression in one copy: `CMaths::Floor((leftValue - leftDelta))`. The
bracket's pseudo-instruction (`#615`) emits nothing but is still in the instruction list when the jump optimiser runs (the
scheduler, which consumes it, comes after), so the backward match stops there and the copy keeps everything ahead of it.
72cae0 matched with the bracket in either of the two arms' copies, and not with it in both. It's invented text unless
libGTASA's columns show the bracket, so tag it (FAKEMATCH #2749).

(fm-2749, 2026-11-17) A same-type cast does the same: `CMaths::Floor((float)(leftValue - leftDelta))` in the
i == iHighestY copy also matches 72cae0, so the cast of a float to float leaves a node in the instruction list like
the bracket's. It's no less invented, so it isn't a cleanup. These keep `n=9` (0xaf0 bytes): a bracket round one
operand (`(leftValue) - leftDelta`, `leftValue - (leftDelta)`), `(int32)` round the call in that copy, the outer
else's or every one, a `floorf` call in place of `CMaths::Floor`, the bracket in the general case's copy instead, and the
general case's if/else as one `?:` of two calls. The outer else as one `?:` of two calls breaks more (0xb01 bytes).
libGTASA has no rows for any of the three copies, so nothing in the evidence picks between bracket and cast.
