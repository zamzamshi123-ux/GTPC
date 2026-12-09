# 2026-11-16: CamControl (527fa0), structure first (cc2)

**Done.** I went through `CCamera::CamControl` in a new order: structure first, then locals against libGTASA's DWARF
(location lists included), then the constants. It went from 655 to 647 in rank-drafts. With the frame masked it went
from 184 to 169, and with the registers masked too from 93 to 86. It's still a draft.

**Learned.**
- With the registers and the frame masked, the block order is already the original's. All 86 lines left are register,
  constant or x87 choices. Even the ped section's four TheCamPosition arms merge as the original's do: the 3.75 arm
  goes into the DoorTwo arm's tail. So the layout, threading, if-conversion and tail-merge levers have nothing to fix
  here.
- The gain came from the car garage block's zone arm. The player's position goes into PlayerPosition ahead of
  `if (pToGarageWeAreIn)` and is copied into CenterOfGarage inside the zone arm. All its stores are then in the zone
  arm, as the original's are. That placement is invented and is marked in the draft. Android's own placement (the
  copy ahead of the test) scores 649/186/95.
- libGTASA gives VehicleApperance a one-instruction r0 range at GetArrPosForVehicleType's argument (#2788's shape).
  Declaring it changes nothing here.
- Several other Android forms changed nothing or made it worse. The scores are in the draft comment.
- The car garage's CenterOfDoorOne.z is an x87 range in ours (weight 1). The original keeps it in memory.

**Next.** First the constants' pieces (0x12/2/6, which the original reloads at 528a64). Then CenterOfDoorOne.z's x87
weight, which has to be 0 or less. Kit: `/home/owner/.cache/gtasa-pc/helpers/cc2/` (rvm.py, sd.py, log.sh).
