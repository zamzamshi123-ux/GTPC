# 2026-11-14: the last bytes of 612f90 and 695090 (last3)

**Done:** about 40 minutes on each of the two drafts #2389 brought close; neither matches, both comments say what was
tried.
- 612f90 `CPopulation::ChooseCivilianOccupation` (3 bytes): the flag is `bool` in Android's DWARF. Every one-case switch
  on it with a nonzero case lowers to `sub al, <case>` (`dec al; je`), a 0 next to another case to `sub al, 0`, and a lone
  `case false` is if-converted, so the original's `test al, al; jne` isn't the bare flag's switch lowering. Thirty-odd
  switch and loop forms in the comment.
- 695090 `CTaskComplexFollowPedFootsteps::ControlSubTask` (19 masked): the original's ebx is the constant 1's temporary,
  and the loop's i shares it. Ours never makes the 1 a colouring candidate; removing the loop's `i = 1` or
  MakeAbortable's 1 makes it one (weight=1) and gives the original's allocation, slots and pops but for the loop's init
  (16 masked with `i = 2`). Symptom 2026-11-14-0447.

**Learned:** C2's constant temporaries can be absent from the colour log altogether (not even a `memory` line) while
their `constant` line shows refs; a probe that removes one use at a time shows which use keeps them out.

**Next:** 695090: what in the original lets the 1 in with both the loop's init and the abort use (maybe a different
shape of the loop's preheader, or of the paths that join at MakeAbortable). 612f90: a switch on something other than the
bare flag whose lowering gives `test`, if one exists.

Helpers: `build/last3/{varm.py,cv.py,col2.py,lc.sh}` in the worktree (cv.py prints the colour nodes per variant; col2.py
reads a colour section that comes after the x87 one, which helpers/colour/col.py misses).
