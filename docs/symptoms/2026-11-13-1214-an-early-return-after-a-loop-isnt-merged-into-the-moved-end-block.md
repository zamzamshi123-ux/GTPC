# An early return after a loop isn't merged into the end block

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** every `return -1` in the original goes to one `or eax, -1` just before the epilogue. With Android's run of
early returns, one `return -1` (the health test after the first loop in `CCopPed::AddCriminalToKill`, 5ddeb0, #492) is
laid out after its `jp` and gets a copy of the epilogue instead: `blocks ... copy L<epilogue> for jmp@178 cost=10
limit=20 -> copied`. The `||` chain's return block is already at the end at `order regs`, and the returns before it fold
into it (`merge sunk n=1 lines 160-160 ... -> L<||'s block>`). The one after the loop never gets a merge line, whether
it's written `<= 0.0f`, `!(> 0.0f)`, or with the earlier tests folded together.

**Try:** only a test whose failure edge jumps straight to the end block gives a single exit: one `if` round the whole
body, or a test inside the `||` chain. No natural early-return form was found.
