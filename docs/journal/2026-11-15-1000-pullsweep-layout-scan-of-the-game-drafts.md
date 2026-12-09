# 2026-11-15: every game draft scanned for a late-layout-pass difference (pullsweep)

**Done:** ran `try-func --diff` on all 71 game drafts and compared the two sides' jump sequences (kind and direction of
every `jcc`/`jmp`/`ret`, aligned with difflib), backward jumps, block order (unique blocks matched one to one,
inversions counted) and small copied tail blocks. Most of the differences turned out to be alignment `jmp`s over loop
padding, if-conversion, register choice or content. Those that are layout:

- 455000 `CPickups::RenderPickUpText`: MATCHED. The string choice's `else continue;` is a NULL test on StringToPrint
  after the chain. Its arm then sits between the insert arm and the join, so the join is pulled
  (docs/symptoms/2026-11-15-1000-*). It needs the dead WeaponType store to be kept (`volatile`) and the loop's
  increments swapped (FAKEMATCH #2610).
- 604500 `CCollisionEventScanner::ScanForCollisionEvents`: fMinVel as an if/else. The original branches with a `jmp`
  over the default, where Android's default-first form stores, then overrides. 2713 -> 2118 bytes. Still a draft.
- 68dc60 `CTaskComplexKillCriminal::CreateFirstSubTask`: the original's dead-store block and the shared `return NULL`
  sit right after the partner loop (store falling into the return), so the return isn't pulled. With the store kept
  (`volatile uint16`, Android's positive test or the negated one), the store block lands after the random test and
  the return is pulled behind it (`pull L47791 after jmp@1062/1065`). What puts it after the partner loop is still
  open: a `jmp` to the store block from an empty block placed there would do it.
- 45f380 `CReplay::PlayBackThisFrameInterpolation`: the original's packet loop isn't rotated (all 27 cases jump back
  to the top test). Ours is (`rot ... S` with helpers/rotate/rot.py). Every case's `break` as `continue` changes
  nothing. Not solved.
- 527fa0 `CCamera::CamControl`: `test; je; mov edi, 2; jmp` against the original's `test; jne` into a shared block.
  The original has set a different register (ebx = 1) before, so it's a register and merge gap, not a layout one.
  Not touched (Camera.cpp has no headroom).
- 612f90 `CPopulation::ChooseCivilianOccupation`: the 3-byte `dec al; je` against `test al, al; jne` is the switch's
  case value. `case false` first, a lone `case false` and both cases written out all if-convert (34 bytes or more).

Drafts claimed in the last six hours or held by other agents weren't touched. Of those, 71a220 (two `je` where the
original has `jne; jmp`), 4b7cd0, 720640, 747eb0, 63e990 and 42de80 show jump-sequence differences too.

**Kit:** `build/ps/` in the worktree (lay.py, jseq.py, jctx.py, cp.py, scan.sh, tf.sh); `build/lay/kit/vr.sh` and
`pv.sh` run a variant through the logging compiler with xdump.py's lay0/lay1 dumps.
