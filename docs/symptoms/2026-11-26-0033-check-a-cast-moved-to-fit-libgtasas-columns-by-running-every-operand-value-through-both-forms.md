# Check a cast moved to fit libGTASA's columns by running every operand value through both forms

Family: tools

**Symptom:** a column fit says the original cast a different operand than ours, and the bytes match with it, but
moving a cast can change a sum's signedness and so what a shift or a mask gives. `CCarCtrl::UpdateCarOnRails`
(436540, #2730) moved its wobble lines' `(Int32)` from the sum of `RandomSeed` (UInt16) and `GetIndex()` (UInt32) to
the index alone (r4b, #4155,
[11-25-2234](2026-11-25-2234-a-casts-place-inside-a-sum-pinned-by-libgtasas-columns-can-give-the-late-numbering-a-dead-block-stood-in-for.md)).
The sum used to be unsigned and is now int, and the y lines shift it right by 3.

**Try:** when the operands' ranges are small, check every value instead of reasoning about it. aud64's `sem.c`
(`~/.cache/gtasa-pc/fm/aud64/`) ran every seed from 0 to 65535 against every 16-bit link address (masked to its
10-bit index as `GetIndex()` does) through the old and new x and y expressions and the float product: 0 mismatches.
The reasoning agrees. The largest sum is 65535 + 1023, so the int never overflows, and `>> 3` of a non-negative value
below 2^31 is the same signed or unsigned. That is why the y lines keep their `sar` (main's carctrl.cpp:2188-2195).

aud64 also re-derived the columns independently and found the sum-cast form fits nothing. With the conversion at
libGTASA's 15, the cast on the index puts the load, `+`, `&`, `-` and `*` all two columns before libGTASA's (a single
offset, gaps 21, 49, 5 and 5 exactly). The cast on the sum gives -5, -5, +2, +2, +2, which no one shift fits. The y
lines can't tell the forms apart: they have no `+` row of their own, because clang shares the sum with the x line. So
their cast follows the x line by analogy and by cl 13's bytes. The two-column offset is the same on the x and y lines.
It is one unexplained two-character insertion between the operand's first `(` (column 15) and `pVehicle`, not a
second anomaly on the y lines.
