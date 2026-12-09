# A constant select whose fall-through arm comes first only needs the first if-conversion stage refused

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** the original keeps `test al, al; jne` between two constant returns, each with its own epilogue, and cl
gives `sete` plus `lea` (as in `CPopulation::ChooseCivilianOccupation`, 612f90).

**Try:** look at which arm comes first in the source before blaming the jump optimiser. Of the
[two stages](2026-11-14-1104-two-stages-if-convert-a-constant-select-and-the-original-escaped-both.md), the second
(the `over` rule, 10753a67) fired in 612f90 only with the -1 arm written first:
`if (b) { return -1; } return 7;` gets `retarget over` and `mov eax, -1; jne; mov eax, 7`, while
`if (!b) return 7; return -1;` and `if (!b) { return 7; } else { return -1; }` never get it. With the first stage
(IfConvert_branch, 1072f76f) patched to return at once and the second left alone, both of the latter give 612f90's
original end byte for byte; with both stages off, the former branches the wrong way (`je` to the 7 epilogue). So the
original wrote the 7 arm first, and only stage 1 refused it.

What stage 1 checks, read off C2 (the branch tuple is a conditional jump on a 646 compare): the compare is the tuple
right before the jump; no other jump goes to the target label; walking back from that label (skipping only tuple kinds
26 and 23, not labels) there's a plain unconditional goto, before it one assignment, before that the branch itself;
the taken arm's first tuple is an assignment of the same kind (609 to the same variable, or 626 the return value in
both), followed by the goto's target label or a goto to it; neither value is volatile; the type isn't a float or a
class; not both compare operands are constants; the select's cost is low enough (1073f45b); the branch doesn't carry
bit 8 of tuple byte 9; and no PGO counts make the branch predictable. The optimiser removes, before the pass, every
cheap thing tried that could have broken one of those: dead stores in an arm (to a local, a loop counter, the
parameter itself), `MI = 7; return MI;`, an empty loop in or between the arms, an unreferenced label, an inline that
returns the constant, the flag tested twice, unreachable returns after an if/else. A side-effect-free search loop with
a `break` survives, but into the final code. A `goto` to another `return MI` does refuse the pass (two kinds of
assignment), but changes registers.
