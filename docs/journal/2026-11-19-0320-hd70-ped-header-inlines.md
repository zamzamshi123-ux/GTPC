# 2026-11-19: hd70, the ped header inlines back in their headers, paid by Android's body-less scanner timers (#3047, #3049)

**Done:** the last bodies of #3047 and #3049 are where libGTASA's DWARF has them, and the full build still matches.

- `CPed::GetPlayerWanted` (libGTASA Ped.h:1102, past the class) is defined at the end of Ped.h after
  `#include "../Core/player.h"`, as Android's Ped.h has it, in place of PlayerPed.h. PedGroup.cpp's
  `CTaskComplexSequence` constructor doesn't move (player.h was already in its unit ahead of TaskBasic.h) and nothing
  else flipped.
- In-class in PedIntelligence.h, as the DWARF has them (each definition has no `decl_line` of its own, so it's the
  declaration's): `CMentalState::IncrementAnger` (787), `CCollisionEventScanner::SetHitByCar` (826),
  `CPedIntelligence::GetNumEventsInQueue` (1407) and `IncrementAngerAtPlayer` (1420). Their bodies in carctrl.cpp,
  PedFight.cpp and Events.cpp are gone. Measured with `il-dump.py`: +3, +2, +2, +2 in every unit that reads the header,
  so +9 for PedGroup.cpp's constructor (5 to 14) and Camera.cpp's four pins.
- What pays for it: the seven scanners' `GetTimer()` (CEntityScanner, CAttractorScanner,
  CVehiclePotentialCollisionScanner, CObjectPotentialCollisionScanner, CPedAcquaintanceScanner, CSexyPedScanner,
  CNearbyFireScanner) are declared with no body, as Android's PedIntelligence.h declares all eight, and libGTASA has no
  body for any of them in any unit (`defsites.py`: undefined). Their only user,
  `CPedIntelligence::SortAndStaggerAllPedsEventScannerTimers`, defines them just ahead of itself, as #3259 did for
  `GetCollisionScanner`. That's -2 each, -14.
- Net -5: the constructor at 0 mod 64 (window 0-5), Camera.cpp's `TheText` 22, `gHandShaker` 33, `"BUSTED"` 53,
  `gHCM` 7, inside the windows of docs/decompiling.md#count-fragile-functions; the full build matches.

**How the payment was found:** a clang AST dump of PedGroup.cpp (`-fms-extensions -fms-compatibility -fsyntax-only
-Xclang -ast-dump`) lists every function our headers give a body, which joined with `defsites.py Code/ --all` on the
demangled name leaves the bodies libGTASA has nowhere in a header (87 for PedGroup's unit); of those, Android's text
declares with no body only the eight scanner timers, Camera.h's four frustum normals and `CMatrix::ScaleAll`. Every
game header PedGroup.cpp reads ahead of TaskBasic.h is also in Camera.cpp's unit, so any payment there moves both.

**Headroom now:** PedGroup.cpp's constructor can take +5 more, Camera.cpp's `gHCM` up to +12 and `"BUSTED"` +9, for
the next header body that wants to go back.

**Left:** #3042 and #3043's copies of `GetBoundingBox` and `GetBoundRadius` in Peds files (PedIntelligence.cpp,
Population.cpp, PedGeometryAnalyser.cpp) go only with the header move for all 22-27 files, which this didn't try.
