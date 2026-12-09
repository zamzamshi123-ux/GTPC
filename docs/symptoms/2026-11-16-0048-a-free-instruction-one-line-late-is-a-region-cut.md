# A free instruction one statement late is an 81-node region cut

Family: order

**Symptom:** an instruction with no inputs in the region (a destructor's `lea ecx, [esp + N]`) comes out a statement
or two later than the original's, in a long straight run of x87 statements (557530's matrix blend).

**Cause:** cl 13's scheduler cuts a region after 81 nodes (#2528), and `#615` bracket nodes count. A free low-priority
integer node issues in the first cycle of its region alongside the first x87 node, or in the first stall where unit 0 is
idle. So where it lands tells you where the original's region starts: 557530's original has it between a `faddp` and its
`fstp`, so its second region starts at that `faddp`, 12 nodes earlier than ours. 12 `#615` nodes (brackets round both
products of the first six lines) move the cut there; all nine lines bracketed works too.

**Try:** read the region's `sched` lines in a logging compile (`sl.py`, `helpers/close2/sch`), find the first node of the
region holding the free instruction, and count the nodes the original needs ahead of the cut. Then check libGTASA's
columns: 557530's lines 708-716 have rows `84, 43, 55, 67, 43, 59, 35`, which are the columns of
`pWeightPhys->GetMatrix().xx = (0.1f * NewMatrix.xx) + (0.9f * OriginalMatrix.xx);` (Android's r15c clang,
`helpers/clangcol/cc.py`): the `+` is at 59 only with the first bracket, the second product at 67/84 only with the second.
