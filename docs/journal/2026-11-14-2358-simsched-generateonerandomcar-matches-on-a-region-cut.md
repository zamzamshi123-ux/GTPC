# 2026-11-14: GenerateOneRandomCar matches on a region cut (simsched)

**Done:** ran #2528's scheduler simulator (ida/sched/kit, repointed to this worktree) on `CCarCtrl::GenerateOneRandomCar`
(430050), the last 9 bytes of which were SetCoors.z's `mov ecx, ebp` issuing ahead of the first product's `fmul; fstp`.
That instruction is the last node of a capped region (81 instructions plus the start node), in the block that starts at
Interp's fdiv. Replaying the region cut one node earlier gives the original's whole order, with no other change, and
nearly any single extra node in that block (647 placements tried) keeps it, so the search was for any natural node
there. libGTASA's row for Interp (1440) gave it: only `((float)(Now - TimeToLeaveLink)) / (float)Time` fits its three
columns at one offset. That pair of brackets is a `#615` at the head of the fdiv block, the region ends at `push edx`,
and the code matches. The masked diff had hidden a second difference: TotalCarsOnMap's five counts were summed in the
reverse of Android's order (`data at 10 of .bss is at both` in try-func); Android's order matches.

The function needs three names its draft kept under NONMATCHING (cheat.h's MADDRIVERS_CHEAT, gamelogic.h's
gbLARiots_NoPoliceCars, VehicleModelInfo.h's IncreaseNumTimesUsed inline, all as Android declares them). They flip
three count-fragile functions elsewhere: Camera.cpp's ProcessArrestCamOne (518500) and Process_DW_HeliChaseCam (51a740),
and Init_overlay.cpp's cHandlingDataMgr::LoadHandlingData (5bd830). In Camera.cpp the names move everything by 4 (il-dump:
TheText 2, gHandShaker 51, gHCM 21, "BUSTED" 47), and by symptom 2026-11-14-2140's map no move of the top block alone
fixes both (TheText at 2 needs BUSTED at 0, which puts gHCM at 38). Left for the maintainer's pad tuning. All other checks
were run with the three names visible to carctrl.cpp only (a temporary guard, not committed): build matches, try-func
--all 0 failed, the nonmatching build builds, check-relocation has only Radar's 9 known bytes.

Second part: rank-drafts' order-only drafts (same instructions, another order) were 45d060, 6cf1a0, 588050, 70e1c0,
41da30, 70e2d0 and 4629e0. 45d060 and 588050 (and 720640, a folded pointer step) are solo94's, 6cf1a0/70e1c0/70e2d0
#2528's, 41da30's and 4629e0's moves are whole blocks with their jumps, which a jcc or jmp ending a region rules out for
the scheduler. A note on 4629e0 says so.

**Learned:** symptom 2026-11-14-2354. A region edge one node off: replay the cut in the simulator first; if the cut
alone gives the original's region, look for the node anywhere in the block with libGTASA's columns, not near the
difference.

**Next:** re-tune the three flipped functions' pads (Camera.cpp's needs more than its top block, see above).
