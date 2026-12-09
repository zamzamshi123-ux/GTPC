# If-conversion reaches an outer test before the diamond inside its arm, so code that folds away later keeps the branch

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** the original keeps `test al, al; jcc` between two constant returns, each with its own epilogue. Every
plain `if`, `?:` or `switch` text of it gets cl 13's `sete`/`lea`, and nothing in the original's arms, before them or
after them shows what stopped the if-converter (`CPopulation::ChooseCivilianOccupation`, 612f90).

**Try:** look for code that returns the same value both ways and sits in one of the arms, usually after the first
`return`: `if (!flag) return 7; if (x) return -1; return -1;`. Stage 1 of the if-converter (C2 1072ed9b, which calls
1072f76f for each conditional jump) is one pass forward over the tuples. It reaches the outer test first. That test's
taken arm then starts with the inner compare, not one assignment, so it's refused and keeps its branch. The pass then
reaches the inner diamond and turns it into a select of two equal values. That select leaves no code, not even the
load of `x`. So no jump has to be removed after stage 1. The arm that blocks it is simplified later in the same pass.
Checked with the logging C2 and tuple dumps right before and after the pass (call at 10735760):
`if (!b) return 7; if (n) return -1; return -1;` and the same with the inner pair in the 7 arm both give
`mov al, [b]; test al, al; jne` with a `mov eax, 7` epilogue and an `or eax, -1` one. With `return -2` inside, the
inner select stays (`setne; add eax, -2`) behind the kept branch. `c ? 7 : 7` and `n ? -1 : -1` are folded when the IL
is read, so they're no diamond and the outer test still converts. A diamond before the test that nothing reads is
deleted before the pass. A test of the same flag again is threaded away before the pass and converts. In 612f90 any
side-effect-free single compare there gives the original's bytes, so the condition can't be recovered (FAKEMATCH
#2679). libGTASA backs the shape: r15c puts the select's row on `return 7;` (the original's 2522:3, two indents)
only when code follows that return, and puts it at the condition's column for the plain `if`. The original's brace is
11 rowless lines later.

The rest of what stage 1 needs, read from 1072f76f, is in [the earlier
file](2026-11-14-1156-a-select-with-the-first-arms-value-first-only-needs-stage-one-refused.md). Two more refusals
come from there. An arm's value that is a load through a pointer (operand kinds 5 and 6) or a volatile variable is
never selected. And the cost limit comes from the table at 10865c48 (9, 10, 12, 7). Under `/Ot` the target CPU picks
the entry, and without `/Ot` it's entry 2. This repo's flags get 12, as symptom 2026-11-14-1104 says. A one-armed `if` (`r = -1; if (!b) r = 7; return r;`) is no
diamond, so stage 1 never looks at it: it keeps a branch, but into one shared epilogue. The cleanup the pass runs
first (1072ebbc: unreferenced labels, jumps to the next label, `jcc L; jmp L`, `jcc L1; jmp L2; L1:` turned into
`jncc L2`) runs to a fixed point, so a jump or label the front end leaves between the arms is gone before stage 1,
unless a real instruction sits in between.
