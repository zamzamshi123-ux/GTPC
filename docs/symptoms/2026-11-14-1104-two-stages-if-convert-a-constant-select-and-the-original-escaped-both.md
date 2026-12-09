# Two stages of cl 13 if-convert a select between two constants, and 612f90's original escaped both

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** the original tests a flag with `test al, al; jcc` and returns one constant from each side, each with its
own epilogue. Every `if`, `?:` or early-return form gives `sete; lea`, and with the if-converter switched off it gives
`mov eax, c1; jcc; mov eax, c2` into one epilogue instead.

**Try:** know the two stages and what each needs. (1) After the optimiser, C2's if-converter (1072ed9b calls 1072f76f
on each conditional jump) turns a diamond into a select node, which becomes `setcc` plus `lea`/`and`. It needs all of
these: the compare is the tuple right before the jump and defines the flags alone; the jump's target label has no
other jump to it; the fall-through side is one assignment and a `goto` sitting right before that label; the target side
is one assignment to the same place, followed by the join label or a `goto` to it. It also needs an integer type of 4
bytes or less that isn't a pointer or a float, two compare operands that aren't both constants, and a cheap enough
select (1073f45b). (2) After register allocation, the jump optimiser's "over" rule (10753a67, the `retarget over` lines
of the log) turns `jcc L1; X; jmp L2; L1: Y; L2:` into `X; jcc' L2; Y`. A select only keeps both branches and both
epilogues if both stages are refused. In a copy of the logging C2 with stage 1 and then both stages turned off (at
1072f76f, and at the call at 10756245), `if (!bTestForUsedOccupations) return 7; return -1;` gives the end of
`CPopulation::ChooseCivilianOccupation` (612f90) exactly: `test al, al; jne` to an `or eax, -1` epilogue, with `mov
eax, 7` and the `return MI` epilogue between them. So the original's end is an `if` that neither stage converted,
not a switch (no switch on the bool can give `test al, al` with both branches kept, see
[the switch rule](2026-11-14-1103-cl13-lowers-a-small-switch-as-a-sub-chain-only-when-a-delta-is-1-or-2.md)). In our
draft both stages fire on every form of the end tried so far. At both stages the two arms sit next to each other and
each has one jump to it, so to keep the branch, one of the conditions above has to fail, and none of the tried texts
of the end makes one fail. The tried forms are listed in the draft's
comment. The switch stays as the closest form, 3 bytes off. The experiment scripts are in
`~/.cache/gtasa-pc/ida/sw/NOTES.md`.
