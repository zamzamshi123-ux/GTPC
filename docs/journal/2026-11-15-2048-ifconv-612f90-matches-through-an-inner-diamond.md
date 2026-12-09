# 2026-11-15: ifconv, what keeps 612f90's branch (if-conversion stage 1 visits the outer test first)

**Done:** `CPopulation::ChooseCivilianOccupation` (612f90, #245) matches, as FAKEMATCH #2679. Its end is
`if (!bTestForUsedOccupations) return 7;`, then a stand-in `if (bAtAttractor) return -1;` and `return -1;`. It was a
draft 3 bytes off as a `switch`. Build, `try-func --all`, `build.py --nonmatching` and check-relocation (the 15 known
bytes) pass.

**How:** read C2's stage 1 (1072ed9b -> 1072f76f), the cleanup it runs first (1072ebbc: labels, jumps to the next
label, `jcc; jmp` skips), and the global optimiser's order (107355ee: the pass is its last step). Then dumped the
tuple list right before and after the pass, with the layout kit's hook on the call at 10735760, on tiny cases. No
later pass needs to remove a jump. The pass goes forward, so an inner diamond in an arm is still a branch when the
outer test is looked at. That inner diamond becomes a select of two equal values a moment later and leaves no code.
The cases: t1 (the plain end, converted), g1/g2 (inner equal pair in the -1 arm or the 7 arm: branch kept, nothing
left of the inner test), g5 (`return -2` inside: the inner select stays), g3/g4 (`?:` with equal arms, folded when the
IL is read: converted), g6 (a dead diamond before the test: deleted, converted), t3's f5 (one-armed: branch, one
epilogue). In the real unit, `if (MI < 0)`, `if (bMustBeMale)` and `if (MaxUsage == 7)` all give the original's end, and a
second `if (bTestForUsedOccupations)` is threaded away and converts. r15c puts the select's row on `return 7;` at two
indents for the `MI < 0` and `bAtAttractor` forms (line-diff: no hunk at the end), as libGTASA's 2522:3 has it, where the plain `if` gets a `shift` hunk.

**Other drafts:** of the drafts whose comments mention setcc, sbb or a select, carctrl.cpp's PickNextNodeRandomly,
worldscan.cpp's CWorldScan::ScanWorld and ProjectileInfo.cpp's Update describe one site in a large difference. None
is a constant select that keeps a branch. Not changed.

**Next:** the rule says where to look when a branch survives between two simple arms: code in an arm that only
simplifies later in the same pass. Notes and names are in `~/.cache/gtasa-pc/ida/ifconv/NOTES.md`. Experiment files
are in `.wt/ifconv/build/ifx/` (`r.sh` compiles 612f90 with a replaced end and the tuple dumps, `lc.sh` compiles a
tiny case).
