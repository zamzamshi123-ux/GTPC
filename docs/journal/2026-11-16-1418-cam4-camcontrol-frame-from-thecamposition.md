# 2026-11-16: CamControl's frame follows from TheCamPosition and the DWARF's locals (cam4)

**Done:** `CCamera::CamControl` (527fa0, draft, on top of #2837) went from 562 to 8 in rank-drafts (23 -> 8 with the
frame masked, 19 -> 6 with the registers masked too); its frame is the original's 0xb4 with every slot in place. The
garage tails' end position goes into TheCamPosition (invented, marked), which alone gave 19. Backed: the DWARF's
directionOfDoor1/2 in both garage blocks, the ped block's `player`, the car block's GroundZ/HeightUp, Android's
`CPed *PlayerPed` arrest test and `ResetStatics = true`, and the arrest block's DWARF floats (neutral). Invented and
marked: two audio-click calls (a shared call's `mov ecx` placement), and a block for the ped zone arm's exit-test
locals, which contradicts libGTASA's block (it starts at FindCenter's call). The static guards' scope names moved
(?BKI@ -> ?BKJ@, ?BFK@ -> ?BFL@), so three alias rows changed.

**Learned:** a local the original keeps at two offsets is two variables even when the DWARF lists one, and the second
can be a function-level local already in scope (symptom of this entry's time). DWARF locals that are each neutral can
move a frame together.

**Next:** (1) the reloads after the car garage's SetCamPositionForFixedMode (`mov ebx, 2` before `mov ebp, 12h`, equal
sched priority, so it's the split order of the two constants' pieces); (2) one scratch turn (`mov al` against cl for
m_bAllowShootingWith2PlayersInCar); (3) the DotProduct at 52aea2, where the x terms sit on recycled symbol numbers
below y/z and the original needs them numbered after z. Kit: build/c4/ in the cam4 worktree (rv.py variant scorer,
fsim.py/tsim.py frame-grouping simulator against the original's slots, fmap.py, sd.py, log.sh).
