# 2026-11-19: pay, CVehicle::ReduceVehicleDamage's one body in Vehicle.h, paid by header declarations Android doesn't have (#3053)

**Done:**
- `CVehicle::ReduceVehicleDamage` has one body now, an inline after the class in Vehicle.h, after an
  `#include "../Core/Stats.h"` for `CStats::GetPercentageProgress`. Ped.h does the same with player.h. The copies in
  Vehicle.cpp and Automobile.cpp are gone, and so is Automobile.cpp's FAKEMATCH tag. Game.cpp's partial
  `class CStats` is gone too: it reads Vehicle.h, so the real class reaches it.
- What pays for it:
  - Free-function declarations that Android's header doesn't have, taken out. For each one, its own .cpp defines it,
    as libGTASA's DWARF has it (`defsites.py`), and nothing else calls it:
    - Ped.h: `RemoveAnimsFromAnimationBlock` (3) and `PlayRandomAnimationsFromAnimBlock` (5), libGTASA Ped.cpp:8653
      and 8672;
    - Object.h: `IsObjectPointerValid_NotInWorld` (2). Android declares it in Object.cpp, ahead of
      `IsObjectPointerValid`.
  - One declaration added: `CFont::GetTokenColour` (+2) in font.h. Android's font.h has it, and so does libGTASA's
    (font.h:294), with no body in any unit.

**Learned** (on c9df14536; il-dump of each unit before and after, then try-func and the full build):
- Stats.h with the body costs these units, mod 64:
  - PedGroup +11 (651 numbers);
  - Camera +10 and +11;
  - carctrl +11;
  - the police unit +11, but only after Vehicle.h, which comes after AudioEngine.h there;
  - Stats +6.
- The payment works out like this:
  - Ped.h's -8 reaches all eleven fragile units, and Object.h's -2 reaches carctrl, Camera, Init_overlay,
    EventHandler, PedGroup and train. That puts PedGroup at +1, inside 5f8180's -4..+1, and Camera at 0/+1.
  - With those, Stats' 55a780 fails. Font.h is the knob that reaches only ControllerConfig, Stats and Init_overlay.
    - Before #3502, taking out `GxtCharOvrStr` (-4) paid it.
    - After #3502, which takes out all three of font.h's Android-absent declarations, the Stats map (count-windows,
      -12..+12) is -12..-9, -5..-3, -1, +1..+4, +7, +10 and +11, and ControllerConfig's is -11..-3, 0 and the even
      numbers.
    - +2 fits both. Of libGTASA's body-less font.h declarations, `GetTokenColour(GxtChar *)` is 2.
  - An extra handy.h change (Android's `GetSecondObject` +2, or `RwIm2DRenderTriangle_BUGFIX` -6) breaks Camera's
    51b850 or 51a740. With no handy.h change, Camera keeps all four.

**Next:** #3051 (operator* in Vector.h): see its issue for the windows.
