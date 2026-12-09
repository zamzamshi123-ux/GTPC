# dupetail: #2551's written-out tails on the register-tie and rotation drafts

From main at 4edafbcb6. Notes only: no draft moved to a match.

The lever (cl allocates registers before it merges identical tails, so a tail written out in every path changes the
priorities but not the final code) was tried on six cl 13 game drafts blocked on a register tie, a priority gap or a
scratch-register turn, with the colouring kit (ida/reg hooks applied to the logging C2: per-block `blk w= n=` and
per-range contributions) and try-func diffs.

**Measured**
- 695090 `CTaskComplexFollowPedFootsteps::ControlSubTask`: writing the MakeAbortable/CreateSubTask tail into arms
  does give the constant 1 its register (FINISHED arm alone -107 -> -98, three inner arms -85), but each copy gets
  its arm's task type as a constant, so the copies don't merge back (46 and 55 masked against 23). The original's
  `mov edi, X; jmp` into one tail rules the lever out here (symptom 2026-11-15-0202).
- 6513a0 `CTaskUtilityLineUpPedWithCar::ProcessPed`: pAnim spans ~110 blocks unreferenced and tv1778 lives in one,
  so the tie can only move by taking ranges off pAnim's spanned blocks; written-out joins lower pAnim (27). The two
  `vecOffset.z = m_fGroundZCoord + fZBlend * (...)` copies are the one place where sharing would give +1, with no
  natural shared form.
- 4d47f0 `CAnimManager::LoadAnimFile`: everything up to the ANP3 reads is register-for-register the original's; the
  turn is lost at `iFlags & 1` taking al out of turn, not ahead of it, so no merged-away copy supplies it.
- 63e990 `CTaskComplexEnterCar::CreateNextSubTask`: the original is one turn further at 63ed39; the bike path's own
  AfterSimpleCarAlign copy (WAIT_FOR_DOOR's shape) and `return CreateSubTask(...)` arms are worse.
- 629920 `CTaskSimpleFight::ProcessPed` (currentCombo first): tv1182 lives in the SWING blocks and the end arms, and
  pPed moves the same way in all of them; the 3 points have to come from blocks where only pPed and the zero live.
- 738b20 not tried (its gap is an inliner weight, #2457, and it's 172 masked off).

**Tools** (worktree build/idareg/, copies of helpers/idareg with W= this worktree): blks.py lists each colour block's
referenced ranges by name; multi651.sh, multi695.sh, multi629.sh run variant files through the logging compile;
tf.sh + mcount.py give a try-func --diff sequence count; runv.sh applies a variant, compares and restores.
