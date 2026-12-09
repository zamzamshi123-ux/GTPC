# 2026-11-15: asm5, the second half of the game drafts: two tagged accepts with gotos

**Done.** Carried on asm3's half of the game drafts (scratchpad list B), live claims left alone (zsrv's ivsr and
ehstate drafts, 6e1a60, 6aab50, SalihOPP's 6d85f0). No draft's comment had a recorded whole-function probe left to
apply. Two now match, each with only its invented parts tagged:

- 627600 `CTaskSimpleGangDriveBy::LookForTarget`: FIXED_RHS written ahead of FIXED_LHS and leaving by a `goto` to a
  label ahead of AI_SIDE's `break;`. The goto's jump is threaded with the AI_SIDE arms' and lands ahead of them in
  the switch end's list, and with the case first FIXED_LHS's copy is merged before it, so FIXED_RHS's own
  `mov al, 3; jmp` after the table jump is kept: #2539's requirement met. FAKEMATCH #2686.
- 695090 `CTaskComplexFollowPedFootsteps::ControlSubTask`: the two `else return pNewSubTask;` as gotos to the final
  return. pNewSubTask's last piece then has no reads in those blocks before allocation (weight 0, memory), the
  constant 1 gets ebx from the top and the frame is the original's. FAKEMATCH #2691.

**Tried, not reached** (a line in each draft's comment where it's new): 72cae0 (gotos don't delay the iHighestY
arm's sunk), 629920 (`do { } while (0)` and KeepIt don't move register weights), 745920 (KeepIt round the flag
changes nothing), 68dc60 (the volatile store block still lands after the random test; RPO puts it right after its
test), 723750 (not compiled: ch22's pool requirement needs 500+ symbols opened ahead of the up row).

**Learned:** a goto is a lever on two things cl decides before cross-jumping: which jump a label's list has first
(2026-11-15-2119), and which blocks read a returned local before register allocation (2026-11-15-2120).

**Next:** the other drafts in list B are scheduler regions (70e1c0, 70e2d0, 710d50), x87 verdicts (6669d0),
pools (723750, 714650) and colouring (629920, 6513a0, 60dc50); see each one's comment.
