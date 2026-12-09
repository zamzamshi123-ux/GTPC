# 2026-11-17: s1f, 6513a0's two picks are fixed by code that already matches

**Done:** CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) is unchanged (54 in the `try-func --diff` sequence count),
notes only. Checked #3034's requirement: the water block's GetPosition() pointer has to be picked before the byte
constant that takes ebx, or that constant's priority has to fall to 9 or below.

**Learned:** with s1's per-block priority hook (#2451's rule), both priorities come from blocks whose code is already
the original's:
- the byte constant is the exception state 4 (`mov ebx, 4` ahead of matCar's first call, `mov [state], bl` after
  matNew's destructor). Its prio is 13 = 7 + 7 - 1: one store in each of two blocks that reference 7 ranges, minus
  one block it lives through that references 1 range.
- the water pointer's prio is 9 = 4 + 4 + 4 - 3: its two defs (the null and non-null GetPosition arms) and its use
  after GetHeightAboveRoad, 2 ranges each, minus the non-null GetRight copy arm it lives through (2 + 1 + 0).

So unless the original has ranges there that leave no code, these are the original's priorities too. The original
more likely made z live across the bike block's pointer, as the integer probe does, or took z's edi before the
constant's pick. With Android's `= vecOffset` and the probe, the copies differ only in stack offsets.

For the coordinator's two questions: the function is over 100 blocks, since x and y's 5-range drop takes the group
path and the per-range hooks see only z, bIsUpsideDown and one later range. #3038's goto form adds no block here. A
label with one predecessor merges into it, and a label that both arms reach is the join itself. The GetPosition arm
(B80) reaches the copy block first in every form, so the call arm (B81) keeps its end kill (1074fc36).

**Not kept / no change:** constant-first tests at six sites; `vecOffset.z < m_fGroundZCoord` (58);
fOriginalHeight declared ahead of fSidePos (71) or of fMinHeight (65); the call arm first (71). The copy as one `?:`
drops z with x and y, but costs 176.

**Kit:** build/k in the worktree (copied to helpers/s1f/): bk.py (s1's per-block priority hook), bid.py (blocks
that reference a range id), pq2.py (pq.py plus the ebx-only constants), run.sh (count plus drop groups per variant),
zk.sh (z's per-range walk from a c8f-hooked log).
