# 2026-11-27: #3750 (inc) Events.h includes PedIntelligence.h and TaskAttack.h after its classes

**Asked (maintainer, 2026-11-27):**
- Take #4256's biggest lead: Events.h's top includes of PedIntelligence.h and TaskAttack.h. Coordinate with pgp and cp4
  first. They agreed, and no zsrv agent had Events.h live (#3750 7219591059).
- Measure EventHandler.cpp's 4c2610 and TaskPolice's 68dc60 (doc63), then re-search the readers' include orders.
- Then do VehicleModelInfo.h's 14 copies, and anything else the model finds.

**Answer:**
- **Events.h's two includes move to its tail**, ahead of PedGroup.h. Five readers' .cpp files get an include line
  each.
- On main 87a1aff91, copies out of order go **684 → 665** (cpo's seq2). Own functions stay at 18.
- `.text` in place: 92.48% → 92.51%. `.rdata` in place stays at 90.23%, so rdl's warning about `.rdata` (#3736
  7214809565) doesn't apply.
- `build.py --link-only --link7`: **378,739 → 377,035** bytes differ (compact), and 375,232 → 373,528 (patched).
- Every object's `.bss` order is unchanged, and so are the bytes. 7 objects are better and none are worse.
- **No count payment is needed**:
  - TaskPolice's 68dc60 matches (try-func), so doc63's 4-byte shift doesn't come back on this tree.
  - EventHandler.cpp's 4c2610 window stays at -8..+12, and PedGroup.cpp's 5f8180 at -4..+1. Both are the same as with
    main's Events.h.
- **VehicleModelInfo.h can't move.** Without its include in Vehicle.h, about 45 units stop compiling (164 errors,
  mostly `VEHICLE_TYPE_*`). The VehicleType enum is in VehicleModelInfo.h, as it is in Android's
  (src/Code/ModelInfo/VehicleModelInfo.h), so every user of CVehicle depends on it. Vehicle.h was left as it was.

## Evidence

- cl 13 writes a plain inline's copy where its body is parsed
  ([11-27-0958](../symptoms/2026-11-27-0958-cl-13-writes-an-inlines-copy-where-its-body-is-parsed-so-definition-order-decides-and-every-called-inline-gets-one.md)).
- In the original's Events.obj, every Events.h body comes ahead of the headers those two includes bring:
  - Events.h: CEvent::TakesPriorityOver to CEventSoundQuiet::GetTargetPosAtHeardTime, 4abc30-4abd10;
  - then EventHandler.h and EventGroup.h, 4abd20 and 4abd30;
  - TaskAnims.h and TaskGoTo.h, 4abd40-4abd70;
  - TaskAttack.h, 4abd80-4abe40;
  - PedIntelligence.h, 4abe50-4abf00.

  So the original's Events.h didn't bring either header in ahead of its classes. Android's Events.h has both at its top
  (:12, :29), but its include lists aren't evidence of order (#4239's audit, doc63).
- TaskAttack.h goes ahead of PedIntelligence.h, as in the run above, and #4256's pair census agreed (TaskAttack.h
  before PedIntelligence.h in 6 units, none the other way).

## What changed

| object | copies, main → this |
|-|-|
| Events | 25 → 15 |
| carctrl | 24 → 21 |
| PlayerPed | 2 → 0 |
| cheat | 5 → 4 |
| script11 | 4 → 3 |
| script12 | 8 → 7 |
| Vehicle | 8 → 7 |

- The Events.h move alone made entryexits and TaskJumpFall 1 worse each. The readers' re-search (#4256's
  `opt.py units`, every step compiled with `cinc.py --steps`) fixed both with one include line each.
- It also gave one line each for Events.cpp, script11.cpp and Vehicle.cpp.

## Tried and dropped

- **Events.h with Vehicle.h first** (model: carai -3): the build differs.
- **Ped.h with AEPedAudioEntity.h after PedIK.h** (model: Ped.cpp -3): the build matches, but 25 own functions move
  (18 → 43). An inline then calls one defined later.
- **No VehicleModelInfo.h in Vehicle.h**: doesn't compile (above).
- **The model's other moves** after these (`opt.py headers`): -2 or less each.
  - Entity.h's ColModel.h, BaseModelInfo.h's ColModel.h, AudioEngine.h, EventHandler.h, glass.h.
  - A whole-game measure each, not taken.

## What's left

The census class (own headers crossing another header's copies) is mostly in units bound by something else:
- carctrl and carai: by `.bss` order (handlingMgr.h's and Camera.h's constants) and 42f3c0;
- TaskCollisionResponse, TaskEmergencyServices and phones: by holds;
- EventHandler: since vt1's #4261 its include list follows the vtable groups' blocks.

Gates: see the pull request.
