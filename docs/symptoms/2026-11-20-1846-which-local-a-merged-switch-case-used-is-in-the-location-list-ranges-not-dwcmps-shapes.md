# Which local a merged switch case used is in the location lists' ranges, not dwcmp's shapes

Family: tools

**Symptom:** a big script switch declares several locals of one type (`pGlobalVar`, `pLocalVar`, ...), the cases'
blocks have no rows of their own (clang merges their tails, so they are line 0), and `dwcmp.py --loclists` reports
no difference whichever local a case of ours uses: it compares each local's location shape (`r5`, `r0`, `=0`), not
where its ranges are, so swapping two locals of one type in one case can't show.

**Try:** read the ranges. `llvm-dwarfdump --name=MANGLED -c libGTASA.so` prints each local's location list with its
address ranges; the local whose range covers the case's block (found by its calls and its shared tail) is the one
the case used. fmrn did this for COMMAND_ADD_FLOAT_VAR_TO_FLOAT_VAR in `ProcessCommands0To99` (465e60, #1118): the
case's block at 32b8e2-32b8f8 (two GetPointerToScriptVariable calls, then a branch into the shared vldr/vadd) is
covered only by `pGlobalVar`'s range 32b8ee-32b8f8 (r5), as Android writes it, so the tagged `pLocalVar` there is
contradicted by the location list, not only by Android's text.

The other way round, a loop counter can be missing from the DWARF even though the loop was there: libGTASA's
`CVehicle::DoHeadLightBeam` (6e0e20) lists no `i`, though rows 10592/10593 at one tab deeper than the body hold all
five unrolled vertices. In an r15c splice the for's `i` is dropped the same way, but a local declared in the loop's
body (#2165's `alpha`) is kept (`dwcmp`: `extra:alpha`, `blocks-extra:1`), so a body local's absence from libGTASA's
DWARF still counts against it.
