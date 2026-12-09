# 2026-11-27: #3751 (uil) the whole-unit shifts are intervals, and the audio ones are AESoundManager.h's place, not the units' IL

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools only. pch7 found that a
constant shift of a unit's own IL fits whole units: AESoundManager +0x9a0 (24 of 26), AECollisionAudioEntity +0x1152
(9 of 9), Collision +0xdd4 (7 of 7) and PC_PlantsMgr -0x11c3 (6 of 6). Starting with the cleanest, find why each unit's
own IL differs by that much, and fix it with backed source changes. Measure the IL offsets before and after, keep own
functions at 18, `.bss` and the count windows, and measure copies out of order and the LINK 7 image.

**Answer:** nothing lands. Two of the four aren't a unit-IL amount at all, and the other two have no backed cause yet.
- **The shifts are intervals.** pch7's number is the smallest shift that fits. The fit allows a range, and only
  Collision's and CustomBuildingDNPipeline's are narrow
  ([symptom](../symptoms/2026-11-27-1923-a-header-whose-precompiled-copies-lead-every-object-gives-only-lower-bounds-so-a-units-fitted-shift-is-a-minimum-not-its-il-difference.md)):

  | unit | shift of its own IL | where the bound is |
  |-|-|-|
  | Collision | +0xdd4 to +0x1f0e | between Placeable.h's CPlaceable::GetMatrix (`ex` 0xc90) and ColModel.h's CCollisionData::GetNoOfSpheres (0x454a) |
  | CustomBuildingDNPipeline | +0x79d2 to +0x7b67 | CompressedFloat.h's two copies ahead of the first record (0x209) |
  | PC_PlantsMgr | -0x3136 to -0x11c3 | AtomicModelInfo.h's Get/SetIsPlantFriendly (0xc511, 0xc58b) ahead of PC_PlantsMgr.h's six (`.pch` 0xb3c8-0xb608) |
  | AESoundManager | at least +0x9a0 | 24 CAESound accessors ahead of CAESound(CAESound &) (0xa1f6) |
  | AECollisionAudioEntity | at least +0x1152 | 9 accessors ahead of CEntity::GetIsPhysical (0x98ae) |

- **The audio units are AESoundManager.h's place.** In all 10 objects with AESoundManager.h's copies, the copies come
  ahead of every own record. AEDoorAudioEntity even has one ahead of Vector.h's `operator==`, which AESoundManager.h
  itself includes. So the cause is where AESoundManager.h's bodies are, game-wide, and no single unit's headers. Both
  layouts that would explain it were built and measured, and both are worse (below).
- **PC_PlantsMgr** is the only object with PC_PlantsMgr.h's copies. Either its IL ahead of AtomicModelInfo.h was 0x11c3
  to 0x3136 shorter, or PC_PlantsMgr.h was that much later in the original's `.pch`. Its copies can't tell which.
- **Collision** wants 0xdd4 to 0x1f0e more IL between CPlaceable::GetMatrix and ColModel.h. Ours there is Camera.h's
  bodies (0xc90-0x37d0), `<new>`'s bad_exception and bad_alloc (0x37d0-0x3ce7), ColLine.h and ColModel.h's
  CBoundingBox. No backed header or body that big was found.

## Done

**Baseline**, main 7dc073d43:
- build.py `matches`;
- cpo2's seq2: 594 copies out of order, 18 own functions;
- `link7.py --compare`: `.text` 0x3f1684 bytes in place;
- `build.py --link-only --link7`: 286,930 bytes differ (patched 283,240);
- pchc's bounds: ok 91, late 127, early 112 of 330, and the per-unit ceiling is 228.

**Trials** (scratch, not landed; each measured with measure.sh):

| trial | bounds ok | copies | own | LINK 7 image | build |
|-|-|-|-|-|-|
| main | 91 | 594 | 18 | 286,930 | matches |
| e1: weather.h first in precompiled.h (the AE headers come with it) | 111 | 617 | 198 | 839,611 | counts and holds |
| e2: AESoundManager.h first | 112 | — | — | — | not built |
| h1: AE out of the `.pch` (weather.h declares `class CAEWeatherAudioEntity;`, weather.cpp includes it) | 80 of 281 | 566 | 23 | 343,794 | 5 count-fragile flip |

- **e1:** the maths and matrix bodies move past their callers, and 180 own functions are held. So the original's `.pch`
  didn't have the AE bodies ahead of the maths headers.
- **h1:** the audio objects come out right. AESoundManager goes 17 → 0, and AECollisionAudioEntity, AEFire,
  AEGlobalWeapon, Fire, player and fxEmitter 1 → 0.
  - It costs 5 own functions: carai's four GetCarToGoToCoors* and GetCarToParkAtCoors, plus AEDoor's and AEFrontend's
    AddAudioEvent and CAEVehicleAudioEntity's constructor.
  - Five count-fragile functions flip: PoliceScanner 4e6f60, Camera 51b120 and 51b850, Stats 55a780 and PedGroup
    5f8180.
  - The LINK 7 image gets 56,864 bytes worse.
  - carai's functions that read a position come out after MellowOutChaseSpeedBoat on main, as in the original.
    CPlaceable::GetPosition (`ex` 0x3bf8) is held by matrix.h's precompiled GetTranslate (0x4c43), and its callers
    wait with it. Under h1, carai parses the AE bodies through Vehicle.h's AEVehicleAudioEntity.h, which comes ahead of
    Physical.h and Placeable.h. GetPosition moves to 0x528c, and nothing waits. So the original's carai had no AE
    bodies ahead of Placeable.h. Either AE was precompiled, or Vehicle.h included AEVehicleAudioEntity.h after
    Physical.h. Ours and Android's include it before, in alphabetical order.
- **Records named:** a plain compile of precompiled.h names only 49 of its 420 records. Named from all 353 units'
  gathers, all but 52 are named (`pchname.py`).

## Next

- Try h1 with Vehicle.h's AEVehicleAudioEntity.h include after Physical.h (and the same for Ped.h's AE members). That
  is the one layout both carai and the audio objects allow. Then re-measure AEDoor's, AEFrontend's and
  AEVehicleAudioEntity's own functions and the image, and pay the five count windows (PoliceScanner, Camera ×2, Stats,
  PedGroup).
- CompressedFloat.h has the same pattern as AESoundManager.h: 8 of 8 copies lead their objects (ColModel ahead of `ex`
  0xda). CustomBuildingDNPipeline's +0x79d2 is that.
- Collision's 0xdd4 to 0x1f0e between Placeable.h and ColModel.h is the cleanest per-unit amount left.
- Scratch is in scratchpad/uil/, backed up to ~/.cache/gtasa-maintainer/uil/: `kit/` (view.py, hdrseq.py, plainil.py,
  pchname.py, with pchc's gatherall.py, bounds.py and waits.py, and pch7's unitfit.py), `measure.sh`, `h1.patch`,
  `pch_e1.h`, `pch_e2.h`, and the measure logs and bounds files.

This entry changes only docs/. The measurements are on main 7dc073d43 with the tree restored (`build.py` matches).
