# The block layout is logged, and says which copy a cross-jump keeps and why a block moved

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: tools

**Symptom:** a near-miss draft has the original's instructions but in another block order: the other copy of a shared
tail kept (a jump forward to a shared `return 0` where the original jumps back up to the first one), two returns the
other way round, an arm laid out after the epilogue, a branch with the other polarity. Most of the close "register"
drafts turned out to be this kind (#2061).

**Try:** the logging compiler's `blocks` lines (docs/decompiling.md, "The block layout"). `order il/regs/final` show
whether a block moved in the optimiser (before register allocation, `retarget known` lines: a flag's tests threaded to a
new block) or in the layout pass (`pull`, `move`, `copy`, `invert`). A `merge` line names the rule, the copy deleted
(its lines) and the copy kept (`->` and `kept jmp@`), and a `retarget twin` line a jump sent into another copy's code
without any merge. Compared with the matching forms, the log showed the cause of each of #2064/#2085's fixes:
583b40's `default: return false;` inside the second switch flipped `merge tail n=1` to keep the first case's
`return true` (line 318) instead of the second switch's (397); 4e1180's case order flipped `retarget twin` between the
swim wake's two arms (255 into 242, or 254 into 267); 63a690's flag tested once made `retarget known` put a new
`return NULL` block where the flag was set, first in `order regs`. For 5d8980 (a draft) it shows `merge sunk` deleting the
first test's `return FALSE` and sending it forward to the last one's: `sunk` always keeps the label's copy, so what's
wanted is a form where the later tests jump to the first return's label. Which of two copies a cross-jump keeps comes
from the order of the two jumps in their label's list, which is why reordering cases or returns alone moves it.
