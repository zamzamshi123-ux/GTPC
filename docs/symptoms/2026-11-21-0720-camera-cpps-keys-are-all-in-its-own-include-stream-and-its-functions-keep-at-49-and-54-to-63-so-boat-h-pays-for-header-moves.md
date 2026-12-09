# Camera.cpp's keys are all in its own include stream, and its functions keep at +49 and +54..+63, so Android's Boat.h pays for header moves

Family: tools

**Symptom:** a header addition Camera.cpp reads breaks `CCam::ProcessArrestCamOne` (518500), so Camera's room on main
was -10..0 with nothing upward. pay8 (#3676) wrote that 518500's keys `TheText` and `TheCamera` are declared inside the
precompiled header. They aren't. The PCH's text ends where Camera.cpp's own line 1 begins, and both are read later,
from Camera.cpp's own includes: TheCamera from Camera.h (its first include) and TheText from `../Text/text.h`
(Camera.cpp:57). So Camera.cpp's include list decides which header additions move TheText as well as "BUSTED". In
our order WeaponInfo.h, World.h and Vehicle.h come before text.h, and door.h after it. Measured with try-func, using
pads (`#ifdef` hooks of N symbols set by `/D`, one compile per value) just before and just after text.h's include:
- Shifts 0..63 of every Camera.cpp key, with TheText moved too or not, in our include order and in Android's
  (alphabetical, which also matches, with TheText at 14 instead of 33): 518500 keeps at 0 and 8..63 (our order
  with TheText moved also fails at 32..38), 51a740 at 0..2, 28..35, 47..49 and 54..63, 51b120 at 0..27 and 49..63,
  51b850 at 0..10 and 38..63. Together that's **0, 49 and 54..63**. pay8's grid had 49 as UNKNOWN.
- With both pads at 0..8, 518500 follows only their sum. TheText's own number decides nothing in that range, and the
  "BUSTED" literal's bucket does (0 keeps, 1..7 break).
- Android's `#include "../Vehicles/Boat.h"` (Android Camera.cpp:83, its own draft), the one Android include this
  unit doesn't read already, moves every Camera.cpp key by +103 (+39 mod 64) and TheText by +237. Re-including a
  header that's already read costs 0 (#pragma once or a guard), so Android's Stats.h, Entity.h, matrix.h,
  PedModelInfo.h and TaskManager.h add nothing. crO's symcount puts Boat.h at 140, but measure it.

**Try:** this is how #2103's `CDoor::RetAxes` landed (+2 in door.h, which reached only 518500). Boat.h (+39), Android's
top-of-file `extern uint8 gCurCamColVars; extern float gCurDistForCam;` (Android 106-107: +1 for gHandShaker, and
+1 for the keys ahead of gCurDistForCam's definition, since defining a declared variable then costs 0), and 16
symbols of DWARF-declared, nowhere-defined declarations in headers Camera reads and only wide-window units also read
(PostEffects.h 452/457/459/460/689, TaskPolice.h 180, TaskJumpFall.h 669, TaskPlayer.h 64, TaskAttack.h
183/337/342/446) put gHandShaker at +59, gHCM and "BUSTED" at +58 and BirdyCam's static at +57. The four functions
keep at those values. cwprobe on the branch moves Camera's room from -10..0 to **-4..+6**. It costs Stats its +2
(-3..+2 to -5..0, door.h's own +2), Init_overlay goes from -21..+27 to -31..+9 and EventHandler from -31..+23 to
-31..+15, and every other unit is unchanged. TaskAttack.h's additions reach Camera, Init_overlay and EventHandler only
(cwpredict), as TaskAnims.h's also reach PedGroup. The other three #2103 moves still break PedGroup (-5..0), and
GetAnim2FireTime breaks ControllerConfig too. Camera has +6 for them now. Raw: `~/.cache/gtasa-pc/research/crR/order/`,
`cwprobe-crR.txt` (zsrv's machine).

**Correction (crU, #3697):** not all of them. `CCam::Process_DW_BirdyCam` (51b850) has one key in the precompiled
header: its constant table (crU's logging compile of Camera.cpp on a03c3a4b8) has `CVector::CVector` at key 8075
(bucket 11, `refs=0`), next to `gHandShaker` (116959) and its own `persistantLampPostPosBirdy` (122157). The PCH's
last symbols are loadingscreen.h's (13461), so 8075 is a PCH key. That's why 51b850's window differs by mode: -11..+17
for a pad ahead of the PCH, -19..+17 for one in Camera.cpp's own stream (crU's `cwprobe --own --full`). 518500, 51a740
and 51b120 have only own-stream keys. The rooms above are from #3685's tree. After #3693's headers Camera's joint room
is -9..+1 (pay9), and #3696's removal of the repeated mid-file `extern uint8 gCurCamColVars;` (Camera.cpp's old :975)
kept it (tid1), as did #3698's Android include order for Camera.cpp (pay10, whose `cwprobe --own --full`
puts 51b850 at -30..+6).

**Two pricing points from cam3 (#3832).** A second include of a header already read costs 0. Camera.cpp has 11 PC-only
includes of headers it already read earlier (Draw.h, ColPoint.h, ColModel.h, stdio.h, AnimManagerData.h,
VehicleModelInfo.h, math.h, PedType.h, Rect.h, skeleton.h, HierarchyIds.h). cwbase's key deltas with them removed were
the same as with them in, so they're no payment either way, whatever symcount charges for an include. And because
51b850's `CVector::CVector` key is in the PCH, a PCH header change that comes after vector.h moves Camera's own-stream
keys and leaves that one where it was. That's an own-stream shift, and 51b850 fails at -8 under one, though the
top-of-file map says it keeps down to -11. So price a Camera payment in a header with `cwprobe --own`, not the
top-of-file map. That was cam3's reason for not removing Init_overlay.cpp's #3824 declarations: with cam3's header
items, Camera would go to +6 (51a740 fails) or -8 (51b850 fails on the own-stream -8).
