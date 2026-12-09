# A call's result forwarded into a sum always sorts first; a known-true `if` stops the forwarding

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** a sum of a call's result and a local, `int m = f(); r = m + x - 54;`, gives `lea eax, [eax + edi - 36h]`
where the original has `[edi + eax - 36h]`, whatever the source order. The commute log shows the single-use local
replaced by the call (`add (sub x #54) 102.011b (call) 803.4a78`): a call's major rank (803) beats any computed
operand, so it is always first, and the first operand becomes the lea's base. Locals, references, brackets, labels,
braces, `do { } while (0)` and `if (1)` all leave the call forwarded.

**Try:** put the sum in another block than the call with a test cl can only drop later, such as a repeated test of a
flag already known true there (`m = f(); if (bFlag) r = m + x - 54;`): the call's result then stays a symbol and two
symbols sort by number (32 x the number, first use numbers them), so the local the original used as the base must be
numbered higher. When the destination is one of the operands (`r = f(); r = r + x - 54;`) the destination is the base
whatever the sort. Matched CPlayerPed::ProcessAnimGroups (6098f0) with the holder used at the top of the function and a
repeated `if (bMotionHasFatAnims)` (FAKEMATCH #2356): each change alone leaves the byte.
