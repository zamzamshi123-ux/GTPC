# 2026-11-16: CamControl's constants follow from DoorWeAreUnder's placement (cam3)

**Done:** `CCamera::CamControl` (527fa0, draft) went from 647 to 562 in rank-drafts (169 to 23 with the frame
masked, 86 to 19 with the registers masked too). `DoorWeAreUnder = 1;` is now the first statement of each door arm
of both garage blocks (an invented order, marked in the source), which puts 0x12, 2 and 6 in ebp, ebx and edi from
5280a8 as the original has them and fixes the train test's `cmp cl, bl`, the pDoor2 arm's `mov edi, ebx` and
CenterOfDoorOne.z's memory stores. `unk_8cc824` became a file static (only CamControl refers to it; the original
reuses pTargetEntity's load across its store), with its alias row. The four stubs 509860, 509880, 509890 and 5098e0
still wait for CamControl to match.

**Learned:** the constants' colouring gap the last five passes chased through C2's split (#2688, #2699, #2702, #2798)
came from one local's def site, not from the constants' own uses or pieces (symptom of this entry's time). The
original's spill store of a constant-valued local inside an earlier block's float run says the def is in that block.

**Next:** the frame, 0xb8 against the original's 0xb4: the fourth byte slot (bJustNotArrested, bFirstPersonWeaponActive,
both GroundFounds, key 9000) sorts above a 12-byte slot (key 10166) and leaves 3 bytes of padding, and the original
groups its 12-byte slots differently (0x14, 0x20, 0x24, 0x30 hold what our sort puts elsewhere); then the zone arm's
Magnitude2D (dx and dy kept on the x87 stack, dy squared first), the reload order after SetCamPositionForFixedMode, and
the DotProduct order at 52aea2. Kit: the cam3 worktree's build/c3/ (rvm.py, sd.py, fmap.py maps our frame offsets to the
original's, log.sh).
