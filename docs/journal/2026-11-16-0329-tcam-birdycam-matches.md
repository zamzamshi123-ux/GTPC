# tcam: Process_DW_BirdyCam matches; CamControl unchanged

`CCam::Process_DW_BirdyCam` (51b850) MATCHED (FAKEMATCH #2756). `CCamera::CamControl` (527fa0) is still a draft, so
the four Camera stubs that wait on it (509860, 509880, 509890, 5098e0) stay in asm.

## 51b850

camdr's requirement (scan positions not live with the first scan's temporaries) came from libGTASA's lexical block
round the lamp-post search: Reset's inlined copy sits outside it. With the search in a `{ }` after
`gHandShaker[0].Reset();` the frame list packs exactly as the original's (`frame-model.py show`): 80 differing lines
to 2, all left in one scheduling order at 51c11e, which a bracket round the lerp's x argument fixes (tagged). The
build then differed again (658 lines): curTime's and `this`'s reloads swap because their first-pass range ids
follow the file's symbol numbering, which Camera.h's NONMATCHING members change. Four unused locals before curTime
(tagged; 1-3 don't, 4-8 do) fixed it. Symptoms 2026-11-16-0328 and -0329.

## 527fa0

Three tail-bool forms (else arm, set before RestoreWithJumpCut, a one-statement dead block): 655 -> 655..667. Not
worked further: the draft is 655 lines off with registers unmasked, and its constant pieces need more than one lever.

Scripts in the worktree's build/tc: log.sh (logging compile of Camera.cpp cut after a line, `NM=` for the build's
flags), grp.py (BirdyCam's slot groups with `$T`s renumbered), var.py (rank-drafts per variant), var2.py (try-func per
variant in the build).
