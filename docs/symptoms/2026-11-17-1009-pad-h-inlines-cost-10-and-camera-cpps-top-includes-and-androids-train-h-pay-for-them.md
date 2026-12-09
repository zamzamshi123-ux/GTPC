# Pad.h's three inlines cost 10, and Camera.cpp's mid-file includes and Android's train.h pay for it

Family: locals

**Symptom:** you add a declaration to a header most count-fragile units read (Pad.h here: `CPad::GetFunctionKeyJustDown`
and `Enable`/`DisableControlsCamera` in-class, +10 symbols), and `CCam::ProcessArrestCamOne` (518500),
`Process_DW_HeliChaseCam` (51a740), `CControllerConfigManager::GetControllerSettingTextKeyBoard` (52fe10) and
`cHandlingDataMgr::LoadHandlingData` (5bd830) flip. A uniform `/FI` sweep doesn't give the windows for it: Camera.cpp
reads `TheCamera` from Camera.h, ahead of Pad.h, and everything else after.

**What it is** (319b8d414; N struct pads after `class CPad`, `/DPADN=N`, which at N = 10 gave exactly the three
inlines' failures; addresses checked against config/functions.csv):

| function | fails at Pad.h shifts |
|---|---|
| Camera 518500 | 1, 3-10, 12-62 |
| Camera 51a740 | 4-24, 33-47, 51-54 |
| Camera 51b120 | 25-45 |
| Camera 51b850 (`Process_DW_BirdyCam`) | 18-24 |
| ControllerConfig 52fe10 | 3-6, 9-12, 16-18, 36, 38, 39, 41, 43, 45, 47, 49, 51, 53 |
| Stats 55a780 | 3, 6, 8, 11, 12, 16, 18-22, 25-30, 35-37, 41, 43, 48, 49, 51, 52, 55, 59, 60 |
| Init_overlay 5bd830 | 5, 7-19 |

So at Pad.h itself the four units share 0, 2 and 63 only. PedGroup.cpp doesn't include Pad.h. `CCam::Process_1stPerson`
(517ea0) never failed. What decides each at +10 (logging compiler, `constants` lines, refs=0):
- 518500: `TheText` (88575) lands in bucket 63 behind the constant -129 and is the last let go, and `"BUSTED"` goes to
  bucket 8 between 5000 and 8; at 0 they're let go before and after `TheCamera` (61). A pad just ahead of 518500 (moving
  B and later symbols, not T) matched 518500 only at +55 and +56, where 51b850 failed.
- 51a740: `gHCM` must be let go before the constant 20 (and not between 2 and 7): window 0-2 or 7-19, and it was at 26.
- 52fe10 and 5bd830 follow their own string literals against constants, so any header in the unit moves them.

**Where it went:** Camera.cpp's fifteen mid-file `#include`s (Heli.h, controllerconfig.h, Pools.h, ...), put where their
code first needed them, went to the end of the top list, where Android has all its includes; the HELI_CAM_* constants went
to the top block, at the DWARF's place (FAKEMATCH #2103's Camera.cpp item); `train.h`, which Android's Camera.cpp includes,
was added. That leaves `TheText` 21, gHandShaker 30, gHCM 15 and BUSTED 61, and Camera.cpp then matched at almost every
`TheText` number: N pads ahead of text.h and 64 - N after it (moving `TheText` alone) matched at N = 0-43, 45 and 53-63
from `TheText` 19. Android's Camera.cpp also includes Boat.h and Stats.h: either puts gHCM out of its window (54, 22).
The mid-file includes alone with the HELI_CAM move gave gHCM 7 and needed `TheText` moved by +1, -1 or -2 for 518500. For 52fe10 and 5bd830, CSprite2d's four members
libGTASA declares and ours lacked (`SetMask`, `DrawTriangle`, both `DrawRotated`, +22 with their named parameters)
moved both to 32, inside their windows: among the fragile units only Camera.cpp, ControllerConfig.cpp and
Init_overlay.cpp read sprite2d.h.

**Try:** sweep pads at the header's own line, not `/FI`, and read which unit-only headers each fragile unit has
(`build.include_tree`): a header only the failing units read is where libGTASA's missing declarations can pay.
