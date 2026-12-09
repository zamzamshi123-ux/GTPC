# Process_DW_CamManCam's stack slots follow gHandShaker's symbol number mod 64

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** `CCam::Process_DW_CamManCam` (`51b120`) differs by 109 bytes, all stack offsets: `this`, two `tv` temporaries,
`curTime` and `targetAngVel` are packed into other slots (`_this$` at -152 instead of -196 in `/FAs`). It isn't the count of
declarations in general (symptoms 2026-11-12-0805, 1009, 1052): it is the number cl gives the symbol of
`extern CHandShaker gHandShaker[6];`, which the function reads (`gHandShaker[0].Reset()`). It matches exactly when that
number mod 64 is 21 or more. Measured by inserting N `void zzPadN();` declarations: in Vehicle.h, the original layout
matched only at N = 0 and 22-64 (65-75 broke again); in Camera.cpp, one declaration anywhere before the `extern` broke it
and any number anywhere after it (top level, just ahead of the function, or as unused locals in its body, 0-66) didn't;
with gHandShaker moved, N = 0-10 and 32-64 matched and 11-31 didn't; declarations ahead of `#include "Camera.h"` gave the
same threshold (10 and 32 matched, 11 and 31 didn't), so it's an absolute bucket, not a distance to another symbol of the
file. The `$<id>` suffixes in the listing (`_ppResults$96646`) count the same symbols, so a header that adds k of them moves
the bucket by k: a plain member declaration counts 1, an inline getter more (`GetCurrentGear` and `GetGearMaxVel` together
took 7). `ProcessArrestCamOne` (`518500`) and `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (`5f8180`, the
#1602 pad, whose comment already says mod 64) behave the same way with symbols of their own.

**Try:** no source form makes it independent of the headers; what decides is where the `extern` sits. Declared where
Android's Camera.cpp defines `gHandShaker` (with the class, ahead of `gPlayerPedVisible`) it matched without #1910's
32-declaration pad and with every reproducer added (GetCurrentGear in Vehicle.h, GetGearMaxVel in Transmission.h, either
as a declaration or inline, Init2dEffects/ReInit2dEffects in ModelInfo.h, IsFlagSet in AnimBlendSequence.h). It still
breaks once the headers ahead of it gain enough symbols to push the bucket past 63 (after this change: 2 more symbols, so 1 is still fine), and then
keeps breaking for 21 more; re-tune by moving the `extern` (or a pad ahead of it) so the bucket lands at 21 or a little
above, which leaves the most room. To see where a header change puts it, run `try-func.py src/Game/Core/Camera.cpp 51b120
--symbol '?Process_DW_CamManCam@CCam@@QAE_N_N@Z'` with 0, 1, 2... `void zzPadN();` lines in that header: the first
failure gives the room left.
