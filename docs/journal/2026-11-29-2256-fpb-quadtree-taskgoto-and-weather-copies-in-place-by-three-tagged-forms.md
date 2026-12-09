# 2026-11-29: #3751 (fpb) QuadTree, TaskGoTo and weather's copies in place by three tagged forms

**Asked (maintainer, cpo9's package B, #3751 [7263331437](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7263331437)):**
fit package B's objects (Core, Animation, Audio, Task, Collision, Renderer) with the smallest form that places their
copies, backed first, else tagged FAKEMATCH under the user's standing approval (1), each under its own cleanup issue.

**Done:** three objects, 7 copies, in one PR:

| object | form | issue | seq2 copies out |
|-|-|-|-|
| QuadTree | InSector back at Android's place (after the FindSector pair, its QuadTree.cpp:164; backed, untagged), plus `#include "../Control/Route.h"` after QuadTree.h for the IL it gives (tagged) | #4415 | 5 → 0 |
| TaskGoTo | AEPedSpeechAudioEntity.h, AEPedWeaponAudioEntity.h, Physical.h and pathfind.h ahead of TaskBasic.h, so pathfind.h's bodies are read on Ped.h's side | #4416 | 1 → 0 |
| weather | an invented inline `WeatherAudioEntityDestructorUser` after AEWeatherAudioEntity.h: an early user of the implicit `~CAEWeatherAudioEntity`, which cl then writes ahead of weather.h's precompiled IsCloudy | #4417 | 1 → 0 |

## Measured

On main 7aededed0 (#4409, #4410 and #4412 in) and on this branch, with cpo9's kit (seq2, `link7.py --compare`,
`build.py --link-only --link7`, imgattr2 with `REF` the matching patched exe, bssdump):

| | main | this branch |
|-|-|-|
| build | `matches` | `matches` |
| seq2 copies out of order | 139 in 41 objects | 132 in 38 objects |
| own functions out of place | 0 | 0 |
| LINK 7 image, bytes differ (compact / patched) | 11,912 / 10,481 | 10,500 / 9,071 |
| `.text` in place | 0x4290b2 (99.82%), 842 objects | 0x429595 (99.85%), 845 objects |
| `.bss` (bssdump) | | 0 of 473 objects differ |

s2diff: 7 fixed, 0 new. imgattr2 gave QuadTree 828, TaskGoTo 454 and weather 94 bytes on main; on this branch only
TaskGoTo's 11 bytes of pad are left. Each unit's object has the same data sections, data symbols and contents as main's
(a scratch compare of the three objects).

## Learned

- **QuadTree's order is a pass-1 InSector.** The original has DoesIntersect's precompiled copy first, then the
  destructor, the FindSector pair and InSector, then the pool's four copies and the held rest. That's Android's
  definition order (InSector after FindSector) once DoesIntersect's `.pch` record comes ahead of the unit's functions,
  so InSector isn't held on it; GetAllMatching and ForAllMatching call InSector ahead of its body and wait, as in the
  original. #3777 had moved InSector up to fit the held order; with the extra IL, Android's place is the one that fits.
  Of 385 headers tried after QuadTree.h, 38 give the order, and 4 add no data to the object (Route.h, TaskGoTo.h,
  TaskInterior.h, TaskPolice.h). Physical.h and the rest bring Camera.h's constants into QuadTree.obj, which build.py
  catches (`ms_pQuadTreeNodePool's section ... is 8 bytes`).
- **TaskGoTo needs more than pathfind.h first.** pathfind.h alone at the top holds GetCoors(CVector &) on CVector's
  precompiled constructor and puts two own functions out. Ped.h's lines 6-12 ahead of it fix both, and dropping one line
  at a time leaves three: AEPedSpeechAudioEntity.h, AEPedWeaponAudioEntity.h and Physical.h.
- **A generated member can be moved by an unreferenced inline that uses it.** cl writes the implicit destructor after
  the first declaration that uses it, even in an inline function nothing calls and that emits no code. Moving
  m_WeatherAudioEntity's definition up instead changes the object's `.bss` order (its `_$S` initialisers), so the
  definition stays where the `.bss` needs it.
- **Not landed, with what was tried** (unit compiles, scored on the object's seq2 entries):
  - Collision's `CColLine()` (4119c0): ColLine.h first puts it later, not earlier; a dead local in Init or an inline user
    at six places doesn't move it.
  - TaskAttack's `CBoundingBox::SetBoundOffset` (61c1a0): of 188 headers at the top only AudioEngine.h places it, and
    that costs `.bss` (res3's finding).
  - phones (Pad.h first), Heli (Vehicle.h first) and ColStore (46 headers at the top): no change. ColStore's GetSize,
    Entity's GetTimeStepInSecondsNonClipped, Frontend's SetLodDistanceScale, AEUserRadioTrackManager's
    GetCurrentDirectory, specialfx's C3dMarker pair and PostEffects' TriggerCameraFlash are precompiled records that come
    *earlier* than the original's; more unit IL only moves them earlier still, so no unit-side include reaches them.
  - AEDataStream: wgv's top-of-file `IUnknown()` user needs a concrete class derived from IUnknown, more invention than
    the 277 bytes are worth here.

## Gates

On the final tree (main 7aededed0 + this branch), each one run on its own:
- build.py `matches`; gta_sa_original.exe sha256 starts 23343eaae1b8ec10, and gta_sa.exe equals config/gta_sa_patched.sha256;
- `try-func.py --all`: 0 failed;
- `build.py --nonmatching --link-only`: built;
- check-relocation.py: 0 bytes differ with no pointer to explain them;
- `link7.py --nonmatching --check`: exit 0;
- `gen-ide.py --check` and `check-build-tools.py`: exit 0;
- `count-windows.py --shifts -2:2`: exit 0, every count-fragile function matches at 0 (none is in the three units): the
  tight ones are 4e6f60 -2..+0, 52fe10 -1..+2 and 5f8180 -2..+1, as on main; the rest -2..+2.

Kit: `~/.cache/gtasa-maintainer/fpb/` (cpo9's, plus u2.py, which scores one unit's compile on its object's seq2
entries, incsweep.py, pre.py, minim.py, dcmp.py and hdata.py).
