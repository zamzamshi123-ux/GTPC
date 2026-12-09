# 2026-11-14: a `for`'s increment-first layout is unconditional (forleak)

**Done:** found where cl 13's front end lays out a `for` (C1XX `for_emit_header_inc_first` 1044D452, from the grammar's
`for` header reduction) and checked C2's `loop_find` for any case that wouldn't flag it. Tried 30 loop forms, places and
pragmas with the block-frequency hook. Reworded the #2181 and #2448 tags with the result.

**Learned:** the front end writes IL as it parses. A `for` with an increment is always `goto TEST; CONTINUE: inc;
TEST: cond; body; goto CONTINUE`, and C2 always takes it for an irreducible loop. Nothing in the loop's text, its place
or the options changes that (symptom 2026-11-14-1150). Only a `for` without an increment, a `while` or a `do` gives a
loop whose exit flow is reset.

**Decided:** #2181 and #2448 stay FAKEMATCHes. Their original verdicts are those of loops that don't leak, and a `for`
with the line table's increment can't give them. In `CalcPedRoute`, `AdvanceCurrentScanCode` only needs 10% more flow
than a non-leaking node loop gives (0.094 against 0.103), so all its verdicts fit loops that don't leak. The difference
from Android's text is somewhere else in the function, or the PC source's loops weren't `for`s there.

**Next:** if someone finds what else in `CalcPedRoute`'s lines 101-162 (two indent levels with no code of their own)
cuts the flow by about 30 before the search, the `for`s can come back. Tools: `/home/owner/.cache/gtasa-pc/ida/forleak/`
(`fq.py` prints each block's frequency for a tiny case; `var.py` and `v*.py` run variants of a real file).
