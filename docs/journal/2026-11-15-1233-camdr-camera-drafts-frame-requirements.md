# camdr: Camera.cpp's two drafts, first differences classified (notes only)

Camera.cpp has two drafts left, ranked with `tools/rank-drafts.py`: 51b850 `CCam::Process_DW_BirdyCam` (95 masked, 10
with `--stack`) and 527fa0 `CCamera::CamControl` (655, 184 with `--stack`). No code change: both drafts get notes at
the top of their comments. No header and no file-scope symbol was touched.

## 51b850 Process_DW_BirdyCam: frame, exact requirement

With `helpers/fsb/realign.py` and `frame-model.py original` every named stack operand has its original offset, which
gives the original's slot groups in our variables' terms. Packing our logged list (frame-model.py's own `pack` and
`quicksort`) with three changes reproduces every slot and their order, the two 512-byte arrays included:

- `$T` for `targetForward * range1 * dist1` (its x member, stored and reloaded in scanPos1's initialiser) not live with
  scanPos1, and `$T` for `targetForward * range1` (its z member) not live with scanPos2. Both scan positions are the
  if-block's escaping locals, live from the block's start (decompiling.md, "Exception handling's aliases" and the
  liveness notes in ida/frame/NOTES.md), so the original's scopes or alias groups differ there. Tried and rejected,
  all changing the code: each search in its own `{}` block (154 off), declaring then assigning (159), the scan
  positions at function scope.
- `this` ahead of curTime in the list. That's the reload order after the lamp-post block (the scheduler keeps tied
  reloads in insertion order, which is the 51bf8f difference too); see symptom 2026-11-15-1233. The colour log has
  curTime dropped and split before this (prio -293 against -402).

Android's `(float)` on t's divisor compiles identically.

Scripts: build/camdr/sim.py and var.py in the camera worktree (sim.py repacks a log's list with live pairs removed or
the order changed; var.py applies text replacements to Camera.cpp, ranks one draft, restores the file).

## 527fa0 CamControl

Its first difference (527fef, the bool flags' bytes) is the frame, and the frame follows the colouring gap idareg
recorded: the original's 1-byte slots sort in the order NeedToDoAJumpCutForGameCam, PretendPlayerInAGarage,
CanTryObbeCam + TargetDyingOrDead, then the rest, which needs PretendPlayerInAGarage at 11+ references; the original
reloads it from memory at each garage test while ours keeps it in bl. Not worked further: the constants 0x12/2/6 still
need splitting first.

## Tools

/tmp/claude-1000 hit its disk quota during this run, so the harness lost every command's output; writing output to a
file under the worktree's build/ and reading it back worked around it.
