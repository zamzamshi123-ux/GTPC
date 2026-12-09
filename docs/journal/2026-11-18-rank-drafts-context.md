# 2026-11-18: show context around ranked draft differences

`rank-drafts.py --show N --context M` now includes adjacent instructions that
compare equal. Context stops at the next difference and uses the same masks
as the hunk itself. The score and default output stay the same.

I ran `tools/rank-drafts.py 6513a0 759790 --show 2 --context 30` against the
compact reference. For #256, the first hunk is at `6519a8`. The expanded view
shows the test on `eax`, the conditional branch and the stack slot's later
floating-point load. The draft stores `eax` on the null path, while the
reference encodes an immediate zero. This is outside the recorded rewrite
at `651888–65188d`. For #346, both hunks still show separately and the output
reports the remaining 59 hunks.

In a standalone VC7 test with the project's optimization flags, a three-word
copy with two zero-valued fallback fields stored the zeros from a register.
Keeping the tested pointer live across a later call changed those same
assignments to immediate stores. This demonstrates the effect of surrounding
code on store selection. It does not establish an equivalent source form for
`6513a0`. Both functions remain drafts.
