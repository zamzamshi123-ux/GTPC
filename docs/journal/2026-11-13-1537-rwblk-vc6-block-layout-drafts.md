# 2026-11-13: RenderWare drafts read with VC6's block-layout log (rwblk)

**Done:** with #2277's `blocks` lines, read the layout drafts it had looked at and the RenderWare drafts whose notes
say layout, epilogue or branch.

- `_rwD3D9Im2DRenderOpen` (7fb480), 9 bytes -> match. The log showed the success arm's `jmp` getting the return's copy
  and the Close arm falling into the shared return; the original needs the success arm pulled up and the Close arm last.
  The form that does it sets result from the index buffer's test and picks the arm with a second test of result:
  `retarget known` sends the failure straight to the Close arm, and `pull L81102 after jmp@81` puts the success arm
  right after the first test. Found by trying the "flag tested twice" family (`flagsplit2`); the arm order of the
  second test matters (`if (result) {...} else Close();` stays at 9).
- `_rwD3D9Im3DRenderOpen` (80e020), 425 bytes -> match, the same form: its notes' "two values of result in two
  registers" was the known TRUE in the threaded success arm.
- `RwD3D9SetLight` (#1915): the empty-arm FAKEMATCH replaced by `equal` set in the else and tested once
  (`if (!equal) { copy } return TRUE;`); `if (equal) return TRUE;` after the if/else stays at 168.
- `_NodeCreate` (806de0), 132 bytes -> match. The allocator log showed why `if (result) { ... } return result;`
  sends result to memory: it's live through the work's five blocks with no reference (prio 2 against nodespec's 3).
  `if (result) { ...; return result; } return FALSE;` keeps the registers (10 bytes) but sinks the third error's
  return into the last. The match: the third error only sets result, as the other two do.
- `RpClumpClone` (749f70), unchanged: the 4-byte reload pair at the loop's join is the copy `merge sunk` keeps from
  the no-frame arm's end; the blocks are the original's, so it's that block's scheduling (note added).

**Not taken:** 7ffff0, 74b420 (claimed by the maintainer's agents in the last hours), CameraBuildParallelViewMatrix
(bacamera.c is in our open #2280), and the drafts whose "branch" notes are about the allocator (7f5b10, 7f8640,
80bf20, 7c78a0).

**Helpers:** `.wt/rwblk/build/x/` (gitignored): `lg.sh <source> <function>` runs the VC6 logging compiler on a unit,
`lv.py` prints each variant's `blocks` lines, `vr.py` scores text-replacement variants with try-func (`/DNONMATCHING`).
