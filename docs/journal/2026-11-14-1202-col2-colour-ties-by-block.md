# 2026-11-14: 6513a0's tie and 695090's 1, block by block (col2)

**Done:** set up #2451's kit (helpers/idareg: hk.py `block`, xp.py) on this worktree's logging C2.DLL only, restored
afterwards, and added `pb.py` (each range's per-block contribution to its prio in a given priority pass, with the
block's w and n), kept in this worktree's build/idareg. Tried natural variants of both drafts and read their prio.

**Learned:**
- 695090: the 1's -107 is +4 (two `test [esi+1Eh], 1`) and -111 of spans; pNewSubTask's split piece (-99, in the
  third priority pass, which only walks 57 of the 78 blocks) spans nearly the same blocks (-115) but gets +10 at its
  entry def (n=5) and +2 at three `return pNewSubTask` reads. A memory-operand use of 1 in any block with n >= 4 would
  give 2n+1; the function has no such use. The loop guard `cmp [eax], ebx` follows from the 1 having ebx (tiny case
  t8), so the loop form isn't the lever. Five more forms: no change.
- 6513a0: blk67's referenced ranges are pVehicle, pAnim, tv1778, tv1693 and $T40949. Five codeless locals or casts in the
  block and two fSidePos forms leave 30/30 (symptom 1202). Since a codeless name adds nothing, the original's extra range
  carries code; the block's code already matches, so the lead is one range fewer in a block pAnim lives through
  unreferenced (31 > 30).
- 527fa0 (CamControl) not started.

**Next:** map colour blocks to code (a `blk` line with the block's first instruction's address would do it) so the
blocks pAnim and the 1 span can be named; then look for a block whose n differs from the original's.
