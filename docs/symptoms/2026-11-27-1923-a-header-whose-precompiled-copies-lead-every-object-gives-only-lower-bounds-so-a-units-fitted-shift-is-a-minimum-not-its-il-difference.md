# A header whose precompiled copies lead every object gives only lower bounds, so a unit's fitted shift is a minimum, not its IL difference

Family: tools

**Symptom:** pch7's `unitfit.py` fits a whole unit with one shift of its own IL
([11-27-1736](2026-11-27-1736-the-precompiled-copies-bounds-are-the-units-il-not-the-pchs-so-no-pch-content-change-meets-more-than-half-of-them.md)),
such as AESoundManager +0x9a0 or AECollisionAudioEntity +0x1152, and you go looking for that much missing IL in the
unit's headers.

**Try:** first print each bound as an interval, not the smallest shift. A row's bounds `lo`/`hi` (bounds.py) allow every
shift `d` in `[P - hi, P - lo]`, so a unit's shifts are the intersection of its rows. On main 7dc073d43:

| unit | rows | shift of its own IL |
|-|-|-|
| Collision | 7 | +0xdd4 to +0x1f0e |
| PC_PlantsMgr | 6 | -0x3136 to -0x11c3 |
| CustomBuildingDNPipeline | 12 | +0x79d2 to +0x7b67 |
| AESoundManager | 24 (and 2 held) | +0x9a0 to +0x991c |
| AECollisionAudioEntity | 9 | +0x1152 to +0x9ac0 |

Only Collision and CustomBuildingDNPipeline give an amount. The two audio units give a lower bound: each precompiled copy
comes ahead of the object's first own record, so `lo` is 0. That's a property of the header, not the unit:
- **AESoundManager.h**: in all 10 objects that have its copies, they come ahead of every own record (42 of 45 rows; the 3
  others are held constructors). AEFireAudioEntity has it ahead of `ex` 0x1328, AEVehicleAudioEntity 0x3852 and
  AEGlobalWeaponAudioEntity 0x7475, against `.pch` offsets 0x9c03 to 0xab96. AEDoorAudioEntity has CAESound::GetpPosition
  ahead of Vector.h's `operator==` (`.pch` 0x4054). Vector.h is one of AESoundManager.h's own includes, so that order only
  fits if the unit parsed AESoundManager.h itself.
- **CompressedFloat.h**: 8 of 8, all ahead of the first record (ColModel ahead of `ex` 0xda, ColTriangle 0x2ed,
  CustomBuildingDNPipeline 0x209, FileLoader).
- AnimBlendSequence.h 4 of 4, Rect.h 12 of 14.

**Moving such a header to the front of the `.pch` meets the bounds but holds the game.** Measured with weather.h (and so
AEWeatherAudioEntity.h, AEAudioEntity.h and AESoundManager.h) first in precompiled.h:
- bounds: ok 91 → 111 of 330, and AESoundManager.h's 15 → 40;
- full build: 198 own functions out of place (from 18), copies out of order 594 → 617, LINK 7 image 286,930 → 839,611
  bytes differ.

The maths and matrix bodies' offsets then come past their callers in most units
([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)).
So the original's `.pch` didn't have those bodies ahead of the maths headers.

**Taking the header out of the `.pch` instead** (weather.h with `class CAEWeatherAudioEntity;`, which its static member
needs no more than, and weather.cpp including AEWeatherAudioEntity.h):
- copies out of order go 594 → 566: AESoundManager 17 → 0, and AECollisionAudioEntity, AEFire, AEGlobalWeapon, Fire,
  player and fxEmitter 1 → 0;
- but own functions go 18 → 23, five count-fragile functions flip (4e6f60, 51b120, 51b850, 55a780, 5f8180), and the
  LINK 7 image goes 286,930 → 343,794.

Most of the own functions are carai's. On main, the functions that read an entity's position (EntitiesGoHeadOn, the
GetCarToGoToCoors* and GetCarToParkAtCoors, MellowOutChaseSpeed) come out after MellowOutChaseSpeedBoat, as in the
original. Placeable.h's CPlaceable::GetPosition is held: its `ex` 0x3bf8 is below matrix.h's precompiled
CMatrix::GetTranslate (0x4c43), the hold of 11-25-1428 through a unit inline, and its callers wait with it. With the AE
headers out of the `.pch`, carai parses them through Vehicle.h's include of AEVehicleAudioEntity.h, ahead of
Physical.h and so of Placeable.h (CAESound() at `ex` 0x2114). GetPosition moves to 0x528c, past GetTranslate, and
nothing waits any more. So the original's carai had no AE bodies of its own ahead of Placeable.h: either the AE headers
were precompiled, or its Vehicle.h included AEVehicleAudioEntity.h after Physical.h. Ours and Android's include it
before, in alphabetical order. The audio objects' order only allows the second.

Kit (scratchpad/uil/kit/, backed up to ~/.cache/gtasa-maintainer/uil/): `view.py GATHER SEQ2 STEM` prints an object in
the original's order with each item's `U` (unit `ex`) or `P` (`.pch`) offset. `hdrseq.py GATHER SEQ2 [HEADER]` prints
each object's precompiled copies as header runs. `plainil.py SOURCE [--pch]` prints every record of a unit's `ex` with
its size. `pchname.py` names a plain compile's `.pch` records from the units' gathered names (52 of 420 stay unnamed).
