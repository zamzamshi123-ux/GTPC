# 2026-11-19: inl, CEntity's, CBaseModelInfo's and CVector2D's inline bodies back in their headers, paid by Android's Rect.h and Vector2D.h members (#3042, #3043, #3052, part of #3051)

**Done** (rebased on 0febdb515): following the maintainer's ruling on #3045 (inline bodies live in their class's own .h or .cpp), every body of
#3042, #3043 and #3052 is where libGTASA's DWARF and Android have it, and the full build matches.

- `CBaseModelInfo::GetBoundingBox` (BaseModelInfo.h:122) and `IsVisibleFromDistance` (94) in the class, with Android's
  `#include "../Collision/ColModel.h"` in BaseModelInfo.h; the 27 copies in .cpp files and AtomicModelInfo.cpp's go.
- `CEntity::GetBoundRadius` (Entity.h:258) after the class, behind Android's three includes (ModelInfo.h,
  BaseModelInfo.h, ColModel.h); 23 copies go, Entity.cpp's untagged one with them.
- `operator*(float, const CVector2D &)`, `operator*(const CVector2D &, float)` and `operator/` (Vector2D.h:46-48) after
  `operator-`, as Android has them; the copies in TaskJumpFall.cpp, TaskPlayer.cpp and WaterLevel.cpp go.
- `CVector::FromCross` in the class: the DWARF declares FromDivide, FromCross and FromUnitCross at Vector.h:69, 77 and
  84, seven lines apart as FromAdd's, FromSubtract's and FromMultiply's in-class bodies (48, 55, 62), and PC's copy
  (70f890) is an inline's. StencilShadows.cpp's body goes.

**Measured:** `il-dump.py` of each count-fragile function, before and after (scratch `ilcmp.py`). The moves alone are +40
at most units' key symbols (Vector.h's two bodies 12, the Vector2D operators about 22, the rest Entity.h's and
BaseModelInfo.h's), and +154 past Entity.h's new includes in units that hadn't read ModelInfo.h. The build then differed
in 5f8180, 51a740, 51b120, 4e4840 and 4e6c30. Top-of-file `/FI` sweeps (shift = externs + 1) of each unit on the moved
tree gave PedGroup 20-25 more, Camera 18-20 and 25, AEPedSpeechAudioEntity anything but 0.

**What pays for it**, all Android's text and the DWARF's members:
- Vector2D.h: `Normal()` (declared in the class, its body after `operator*` as Android has it), `operator-=` declared
  (Vector2D.h:39), `Set` (53) and `operator==` (50): 19 more in every unit. Android's `operator!=` (51) is left out: with
  it Stats.cpp's ConstructStatLine (55a780) moves.
- Rect.h: `GetCenter` (Rect.h:37), `operator==` and `operator!=` (40, 41): 15 more, only in the units that read Rect.h
  (PedGroup, Camera, ControllerConfig, carctrl, Init_overlay; not Stats, EventHandler, shopping, train or the audio
  units). Costs measured one by one on PedGroup.cpp's `CTaskComplexSequence` constructor: `operator+=(const CVector2D &)`
  declared 2, `IsInside(const CRect &)` 2, `DoesIntersect(const CVector2D &, float, float)` 4, `GetCenter` 5,
  `operator==` 5, `operator!=` 5, `#include "Maths.h"` 0. On 759071a35 the set was 11 (`+=`, `DoesIntersect`,
  `GetCenter`); main's later commits moved Camera.cpp's 51a740, and pads in Rect.h itself (0 to 20) then kept all five
  Rect.h units only at 4 more, so 15.
- Each unit's fragile function then matches (`try-func.py` on all eleven units), and so does the full build.

**Not done: `operator*(const CVector &, const CVector &)` (#3051).** In Vector.h it's 7 more symbols ahead of
`AudioEngine` in AEPoliceScannerAudioEntity.cpp's unit. Its FinishedPlayingScannerDialogue (4e6c30) keeps its two loads'
registers only with -3 to +5 or +34 to +45 there (a top-of-file sweep of that unit; pads just ahead of the
`AE_PS_*` globals, every fourth count from 0 to 60, move nothing), and FromCross's in-class body already takes 2, so 9 doesn't fit. Paying it
back needs -4 to -12 in a header read ahead of AudioEngine.h (Vector.h, Quaternion.h, the anim headers, WeaponInfo.h or
the audio headers) with the same amount back after it, and nothing backed was found there. Physical.cpp and Floater.cpp
keep their copies, tagged with that reason.

**How the windows were found:** every header Stats.cpp, PedGroup.cpp, Camera.cpp, ControllerConfig.cpp and carctrl.cpp
read was compared with Android's header of the same name for functions ours never mentions; Rect.h's are in four of
those units and not in Stats or the audio units, which is what let the units be paid separately. The police unit only
follows what comes ahead of AudioEngine.h, so additions to Vector2D.h and Rect.h (after it, or not read) don't reach it.

**Next:** #3051's operator* waits for a backed removal ahead of AudioEngine.h. #3382's ColStore.h and
GenericGameStorage.h bodies aren't touched here (their .bss).
