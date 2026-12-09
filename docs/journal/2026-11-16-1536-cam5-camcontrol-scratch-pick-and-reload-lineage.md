# 2026-11-16: CamControl's scratch pick, and where its reload order comes from (cam5)

**Done:** `CCamera::CamControl` (527fa0, draft, on top of #2850) went from 8 to 6 in rank-drafts (still 6 with the frame
and registers masked). pTargetEntity's store in each innermost arm of the two-player block (invented, marked) gives the
original's `mov cl, [esi+44h]`. A `{ }` pair renamed bPreviouslyArrested's guard scope (?BKJ@ -> ?BKL@), so its alias
row changed.

**Learned:** the byte test takes no round-robin turn (rothook logs no pick in that block); it follows liveness. The
reload order after SetCamPositionForFixedMode is the free-list parity of the fifth split's pieces (symptom of this
entry's time): one more piece popped ahead of 2's range 30 flips it. The DotProduct at 52aea2: every form tried keeps
the x members on C1-time numbers (v1+0/v2+0, $4881/$4888) and y/z on late-split ones ($5146-$5312); by the rank rule
the x product (2776h) sits below y (8a76h) and z (9f36h), and the original's z, y, x code needs it between them.

**Next:** find a statement that adds one piece to a range below 30 in that split pass (the lineage kit shows which); for
the DotProduct, find what makes a CVector's +0 member late-split. Kit: build/c5/ in the cam5 worktree (rv.py, rvl.py
line-edit variant scorer, log.sh, lin.txt, sp.cc).
