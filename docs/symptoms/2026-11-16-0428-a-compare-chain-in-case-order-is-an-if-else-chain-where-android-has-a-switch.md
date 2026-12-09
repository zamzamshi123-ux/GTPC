# A compare chain in case order is an if/else chain where Android has a switch

Family: flow

**Symptom:** where Android has `switch (GetModelIndex())` with a dozen sparse cases, ours compiles a byte-indexed jump
table (`lea ecx, [eax - 197h]; cmp ecx, 0C2h; ja; movzx ecx, byte [ecx + G]; jmp [ecx*4 + G]`) and the original loads
the index once (`mov ax, [esi + 22h]`) and compares it with each case in Android's case order, grouped cases as
consecutive `cmp ax, k; je` pairs. `CAutomobile::PreRender`'s component switch (6aab50): 424, 486, 524, 443, 525, 531,
530, 532, then 568 and 434, 432 and 601, 407, 477.

**Try:** write it as `if (GetModelIndex() == 424) ... else if (GetModelIndex() == 486) ...`, a grouped case as `== 568 ||
== 434` in the original's compare order: cl CSEs the loads into one `mov ax`. That alone took 6aab50 from 426 to 216
masked instructions (284 to 62 with the frame masked), as the jump table had moved every block after it. A switch of
those cases under cl 13 is always the table, so the chain is read off the bytes; check the arms' `break`s are gone and
that the function's statics change their scope numbers (`?aBanditoSuspensionComponents@?LM@` became `?NJ@`), so the
non-matching link needs their `config/aliases/` rows renamed.
