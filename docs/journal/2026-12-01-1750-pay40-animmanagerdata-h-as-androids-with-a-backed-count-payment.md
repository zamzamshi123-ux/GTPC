# 2026-12-01: AnimManagerData.h as Android's, with its count payment from Android's and the DWARF's own text (#4475)

**Done:** rw2's "R5" lands with a payment that holds every count-fragile function, and every part of it is
backed.

- **R5 (rw2):** AssocGroupId and AnimationId move from AnimManager.h to AnimManagerData.h, where libGTASA's DWARF
  declares them (AnimManagerData.h:28, :204).
  - AnimManagerData.h no longer includes AnimManager.h.
  - AnimManager.h includes AnimManagerData.h, as Android's AnimManager.h:6 does.
  - WeaponInfo.h, clothes.h, player.h, Ped.h, PedModelInfo.h, TaskAttack.h and Vehicle.h include AnimManagerData.h,
    not AnimManager.h, as Android's do.
- **ext5:** AnimManagerData.h keeps only the enums, as Android's does.
  - ConvertBoneTag2BoneName and ConvertPedNode2BoneTag are declared in RpAnimBlendClump.cpp, as in Android's
    RpAnimBlendClump.cpp:13-14.
  - aStdAnimations is declared in AnimManagerData.cpp, as in Android's AnimManagerData.cpp:5.
  - aStdAnimDescs goes after CAnimManager in AnimManager.h. It needs AnimDescriptor, and Android declares it nowhere.
- **DamageMgr.h's DT_PLANE_*** are the DWARF's anonymous enum (DamageMgr.h:82), Android's text, in place of #defines.
- **BigMessageInUse's extern** moves from hud.h to messages.cpp, as Android's messages.cpp:11 has it.

Measured on main 679c12c5f:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too), twice |
| copies out of order (cen6 on the LINK 7 maps) | 43 in 17 objects | **42** in 16 (script11's GetTotalTime) |
| own functions out of place | 0 | 0 |
| `.text` in place (LINK 7) | 0x42a620 | 0x42a642 |
| LINK 7 image (`--link-only --link7`) | 4,153 bytes differ | **4,109** |
| strict | 19,959 byte-exact, 0 SUSPECT | 19,962, 0 SUSPECT |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |

try-func --all gives 0 failed, `--nonmatching` builds, check-relocation finds 0 bytes, data coverage is 0x0 of 0xc3,
pairreg fixes 1 pair and reverses none, and no non-`.text` symbol moves.

**Count windows narrow in three functions.** All of them still match at 0, and config/count-windows.csv is rewritten
with `--write` (the user's rule, 2026-12-01):

| function | main (-2:2) | this |
|-|-|-|
| Camera 51a740 | -2 +2 | **-0 +2** |
| ControllerConfig 52fe10 | -1 +2 | **-2 +1** |
| Stats 55a780 | -0 +1 | **-2 +0** |
| AEPoliceScanner 4e6f60 | -2 +0 | -2 +2 |
| PedGroup 5f8180 | -2 +1 | -2 +2 |

cwprobe --full: AEPoliceScanner -11..+0 -> -7..+2, carctrl -3..+32 -> -21..+22, Camera -2..+10 -> -0..+12,
ControllerConfig -1..+11 -> -7..+1, Stats -0..+5 -> -2..+0, PedGroup -4..+1 -> -3..+2, TaskAttack -31..+21 -> -11..+32.

**Learned:**
- R5 isn't a uniform +40. In carctrl.cpp the bone enum and the three externs move from Vehicle.h (line 50) up to
  player.h (line 14). That moves TheCamera (Camera.h:1093) +40 and leaves CPopulation::m_LoadedBoats alone.
- In AEPoliceScannerAudioEntity.cpp, AESoundManager and s_SlotState are the first things the unit reads after the main
  `.pch`. Both move +40, as the symbols move from the unit's Vehicle.h into the `.pch`'s AnimManager.h.
- Full 64-shift maps on R5 show a uniform payment keeps 4e6f60 at -12..-3 or +13..+24, and 430050 at -42..-1 or
  +3..+19. So "-40 or +24" wasn't the only way.
- ext5 (-5) keeps both, but breaks Camera 51a740, Stats 55a780 and PedGroup 5f8180. The enum (+4) puts Camera and
  PedGroup back, and Stats lands in its window's hole.
- BigMessageInUse's -1 moves only Stats' literals: hud.h is first read after StatsDisplayList.h's lists. Camera and
  Init_overlay, its other fragile readers, keep. A literal-only sweep after Stats.cpp's includes keeps at +1..+4 and
  +7.
- A redeclaration of an extern the unit already has (Android's `extern char gString[];` in Stats.cpp) costs 0 symbols.
  cwbase's keys are identical with and without it.
- Dead ends:
  - Android's `#include "Crime.h"` in AEPoliceScannerAudioEntity.h costs 39, and moves s_SlotState and AudioEngine but
    not AESoundManager.
  - weather.h -> AEWeatherAudioEntity.h undoes #4288.
  - Android's carctrl.h without pathfind.h loses pathfind.h's copy run.

**Next:** replay's 3 copies, with R5 in, need the maintainer's `.pch`-list move (rw2's replay-v1.diff, SHORT ->
MATHS).
