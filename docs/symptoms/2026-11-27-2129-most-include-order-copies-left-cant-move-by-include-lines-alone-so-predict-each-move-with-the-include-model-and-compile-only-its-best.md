# Most include-order copies left can't move by include lines alone, so predict each move with the include model and compile only its best

Family: tools

**Symptom:** cen6's census (#3750 7225423538) counts 111 copies whose order is an include-order cause, after the
maintainer's inc pass had already moved 43 units' include lists (#4256, its
[journal](../journal/2026-11-27-1430-inc-units-include-orders-from-the-originals-copy-order.md)) and Events.h's two
(#4265). inc2 (#4283) could land only 11 of the 111, in four files. Every other candidate it compiled either held own
functions, changed data, broke a count-fragile function or needed another kind of line.

**Try:** predict first, then compile. inc2's `model.py` (zsrv's scratch `fm/inc2/kit`) is an independent build of the
maintainer's no-compile model: it walks a unit's includes in parse order, with `#pragma once` and the precompiled
header's closure skipped, cuts the stream into segments, and puts each plain head-region copy (not a template,
precompiled, held or implicit copy) at its body's line. On main it gives 146 copies out of a longest increasing run
where the real build has 123, over 43 units, with few adjacent disagreements (EventHandler 25 = 25, PedIntelligence 8
against 6, PedAttractor 5 against 1). It doesn't model `.pch`-offset merges or holds. `search.py` tries greedy single
moves of a unit's include lines (`cpp`) or of a header's lines summed over its readers (`hdr`), and `trial.sh` builds
and links the best. What landed, each backed by the unit's own copy run in the original:

| file | move | the original's run | copies out of order |
|-|-|-|-|
| AnimBlendAssociation.cpp | List.h, AnimBlendNode.h ahead of AnimBlendAssociation.h (main's :5-7) | 4ce800/820 ListLink, 4ce850-870 CAnimBlendNode, 4ce880-900 the precompiled Sequence/Hierarchy, 4ce910 IsFlagSet, 4ce920/930 ClumpData | 3 → 0 |
| Init_overlay.cpp | VehicleAnimGroupData.h, population.h first (main's :12-13) | 5b9e30-5b9eb0 CVehicleAnimGroup, 5b9f30-5b9fd0 CPopulation's setters, then 5b9ff0 CCam, 5ba000/020 CDecision | 7 → 1 |
| AudioEngine.h | AECollisionAudioEntity.h after AEScriptAudioEntity.h (main's :8-11) | destructors 506b20-506c20, then ~CAECollisionAudioEntity 506c30 | 8 → 7 |
| World.cpp | copped.h right after World.h (main's :1-4) | 5630f0 ~CPtrListDoubleLink first | 2 → 1 |

seq3 488 → 477 on c72915f1a (aud118), only in those four objects, 6 pairs fixed and 0 reversed. Android's include
lists differ in all four (clang's build, so they neither back nor contradict). World.cpp's refines #4082's
copped.h-first, whose gain holds.

**Why the rest didn't** (each trial built and linked, on 7dc073d43 to a3bb11958):
- **Holds.** pickups (Weapon.h first), script9 (AtomicModelInfo/PedIntelligence/PlayerPed) and TaskGoTo (TaskCar.h
  first): own 18 → 24. TaskCollisionResponse.h ahead of TaskAnims.h, Android's :10-11 and hdr2's lead: own 18 → 29
  (TaskCollisionResponse 5 → 11). BaseModelInfo.h's Camera.h after ColModel.h: script9 +3 own.
- **Static initialisers.** script9's AtomicModelInfo.h alone changes `_$E[_MIN_HORIZONTAL_ACCEL]`'s `.bss`; TaskAttack
  (AudioEngine.h first) and TaskCar (Automobile.h after TaskCar.h) change `.bss` initialiser order, and the build
  differs at 851f30 and 852140.
- **Count-fragile functions.** PedGroup's TaskCarAccessories.h after Events.h, or TaskAnims.h ahead of TaskBasic.h
  (hdr2's lead): 5f8180 breaks, the build differing at 5f7867.
- **A pair reversed.** Entity.h's ColModel.h ahead of ModelInfo.h: Entity 7 → 6, streaming 42 → 41, own 18, but
  streaming's CVector(MMM)/GetBoundRadius pair reverses, so it was dropped under the no-reversal rule.
- **Not an include line.** VehicleModelInfo.h's copies (garages, script9/10/12, Automobile, Vehicle, carai, carctrl)
  come after the `.cpp`-level headers (door.h, Events.h, PedIntelligence.h) in the original, so its Vehicle.h didn't
  include VehicleModelInfo.h; ours must, for the VehicleType enum (#4265), and even at Vehicle.h's tail the model
  leaves them all. Pools.h after PedGroup.h (Events, PedIntelligence, taskallocator) can't move either, as
  PedAttractor.h's in-class `operator new`/`delete` need Pools.h first.
- **A header-level include.** PedIntelligence.obj's 7: the original parses TaskSecondary.h and TaskGoTo.h ahead of
  PedIntelligence.h's bodies in every unit (pairs 7 of 7, 6 of 8). That's an include inside PedIntelligence.h, which
  adds headers to readers' closures, so measure the count first; not tried.
- AnimBlendUpdate.cpp's AnimBlendNode.h first leaves its count: the precompiled CQuaternion/Hierarchy copies are still
  after TaskAnims.h's, as our IL ahead of AnimBlendAssociation.h is below their `.pch` offsets (11-27-1736).

**An include move also reorders one-slot vftables.** aud118 (#3750 7228183749): AudioEngine.h's 61 readers rebuilt,
57 identical outside `.debug` and the header timestamp, and only AudioEngine.obj's `.rdata` vftable COMDATs reordered.
By config/data's AudioEngine.csv the original has Frontend at 862e54, Script 58, GlobalWeapon 5c, Explosion 60,
Collision 64 and Weapon 68. Before, LINK 7 had Collision 58, Frontend 5c, Explosion 60, Script 64, Weapon 68,
GlobalWeapon 6c; after, Frontend 58, Explosion 5c, Script 60, Collision 64, Weapon 68, GlobalWeapon 6c. Collision
gained its address and Explosion lost its own, so 2 are at the original's address either way and `.rdata` bytes in
place are unchanged (0x40ee4), though the relative order is better (3 of 6 out → 2). The run starts at 862e58, not
862e54, on both sides because AEWeatherAudioEntity.obj's `.rdata` constants are laid out differently, which aud118
gave to the maintainer's `dat` (#3736 7228184088). So check `.rdata` per symbol after an include move in a header
with vtables, not just the copy count.
