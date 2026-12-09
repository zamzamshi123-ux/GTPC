# 2026-11-28: #3751 (gng) the Streaming.h contradiction is Gangs.cpp's and ClothesBuilder.cpp's own IL, and nothing backs what they parsed

**Asked (maintainer, 2026-11-28):** IplStore, pathfind and streaming want Streaming.h later in the precompiled header,
but CGangs::ChooseGangPedModel (ex 0x6dde) has only 0x206 of room before Streaming.h's precompiled HasModelLoaded
(`.pch` 0x6bd8), and the original has it in place. So either the original's Gangs.cpp had about 0x4800 more of its own
IL ahead of ChooseGangPedModel, or IplStore, pathfind and streaming had that much less. Find out which, and fix it if
it's backed.

**Answer:** the gap is on Gangs.cpp's side, and on ClothesBuilder.cpp's. The original's objects show it without any
assumption about where Streaming.h is in the precompiled header. But nothing backs what those two units parsed: no
header, body or table that mobile and PC share is missing from them. With Streaming.h after entryexits.h, and a
header with enough IL (Ped.h) in each of the two units, the build matches and every measure improves. That's below
as an experiment for the maintainer's ruling. **Nothing landed.**

Numbers are on main 71dac1999, from uil2's `measure.sh`:

| build | copies out of order (seq2) | own out of place | `.text` in place | LINK 7 image, bytes differ (patched) | `.bss` |
|-|-|-|-|-|-|
| main | 354 | 15 | 0x3fd3a2 | 202,375 (200,366) | - |
| E1: Streaming.h after entryexits.h | 342 | 17 | 0x3fb378 | 210,680 (208,673) | 0 of 473 objects differ |
| E2: E1, with Ped.h in Gangs.cpp and ahead of OctTree.h in ClothesBuilder.cpp | **340** | **15** | **0x3fd7ca** | **201,452 (199,445)** | 0 of 473 objects differ |

## Why it's Gangs.cpp's side

- **It doesn't depend on the precompiled header's order.** HasModelLoaded is one `.pch` record, and every unit sees
  the same offset for it. In the original:
  - IplStore.obj has Streaming.h's eight copies (GetStatus through GetIplFlags, HasModelLoaded among them) after
    script.h's GetMissionEntities (our ex 0xb042) and before Ped.h's GetPedState (0x11f62). The run is a plain merge by
    key: the U records rise monotonically and the P records are in `.pch` order. So HasModelLoaded's key is greater than
    IplStore's IL ahead of the end of script.h.
  - Gangs.obj has ChooseGangPedModel in place. So its key is greater than HasModelLoaded's.

  Together: the original's Gangs.cpp had more of its own IL ahead of ChooseGangPedModel than IplStore.cpp had ahead
  of GetMissionEntities. In ours, Gangs has 0x6dde and IplStore 0xb042, so ours is at least 0x4264 short (0x482b with
  our spacing of GetStatus to HasModelLoaded). pathfind gives the same in a weaker form. RequestPathRegion, 0x543 after
  HasModelLoaded, follows CNodeRoute::Add (0xa3f1) in the original, so Gangs is at least 0x30d0 short of pathfind.
- **ChooseGangPedModel is really not held in the original.** Black box (cl 13 itself): under Streaming.h last,
  Gangs.obj comes out ..., SetGangPedModelOverride, Initialise, ChooseGangPedModel. Initialise is held anyway, because
  it inlines SetGangWeapons, which is defined after it. Two held bodies come out in key order. The original has
  ChooseGangPedModel (5de5a0) ahead of Initialise (5de680), so ChooseGangPedModel wasn't held. The definition order is
  libGTASA's (DWARF lines: SetWillAttackPlayerWithCops 34, GetWillAttackPlayerWithCops 44, CGangInfo() 58,
  ~CGangInfo 72, Initialise 83, SetGangWeapons 99, SetGangPedModelOverride 118, ChooseGangPedModel 130). libGTASA
  inlines HasModelLoaded at Gangs.cpp:151, so the call is the source's, not a form of ours.
- **IplStore's IL can't be shorter.** The copies ahead of GetMissionEntities in IplStore.obj are CEntity's,
  CPhysical::GetMoveSpeed, CObject::GetRelatedDummy and CBaseModelInfo's, so Placeable.h, ColModel.h, Camera.h,
  BaseModelInfo.h, ModelInfo.h, Entity.h, Physical.h and Object.h were parsed by the unit ahead of script.h. None of
  them can be precompiled: BaseModelInfo.h includes Camera.h for TheCamera's LODDistMultiplier, and Camera.h's
  dynamically initialised constant is only in the units that include it. Their body counts are Android's (Placeable.h
  39 bodies to Android's 38, ColModel.h 32 = 32, BaseModelInfo.h 46 to 48, Entity.h 77 to 76, Physical.h 33 to 32,
  Object.h 11 to 12).
- **ClothesBuilder.cpp is the same case** (uil2 had it as the other unit holding under a later Streaming.h). Its
  original starts with Streaming.h's GetStreamingBuffer and GetStreamingBufferSize (5a4110, 5a4120), ahead of
  OctTree.h's IncludeAlpha (ex 0x6e29). Under E1 those are at `.pch` 0xbf19 and 0xbf7a, and PreInstanceClump
  (0x88c5) is held. So it is about 0x5100 short ahead of OctTree.h.

So no single Streaming.h place fits the units as they are. Gangs.cpp allows at most +0x206. pathfind needs at least
+0x32d6 and IplStore at least +0x4a31. shopping's SetAnimationsAreDeletable (upper bound 0xc590) allows at most
+0x52a7. streaming.cpp's copies are stub runs, not a merge by key, so they bound nothing. Streaming.h after
entryexits.h (+0x51d9) is the one place that meets IplStore, pathfind, shopping and ColStore. Gangs.cpp and
ClothesBuilder.cpp are then the two units whose own IL has to be longer.

## What Gangs.cpp could have parsed (nothing backed)

- **Our Gangs.cpp against Android's and libGTASA's:** the same 8 functions in the same order. The statics and the
  colour tables (Gangs.cpp:15-17 in libGTASA) are the same. Save and Load are in GenericGameStorage on PC (5d3a60), as
  their DWARF declarations in Gangs.h say. libGTASA's file table for the unit has Gangs.h, PopCycle.h, Population.h,
  streaming.h, WeaponInfo.h, PedType.h, Game.h, dma.h, Endianness.h and the maths headers. That's only the headers
  whose types are referenced, so it can't rule an include in or out. The headers only Gangs.cpp reads (PedType.h,
  population.h, PopCycle.h, pathfind.h, carctrl.h, zones.h, Game.h, WeaponInfo.h) have Android's bodies, give or take
  one to three each. That's a few hundred bytes of IL, not 0x4800.
- **Black box** (`scan.py`): Gangs.cpp with each of the 381 game headers included after its last include, compiled by
  il-dump's cl copy.
  - 356 of them leave `.bss`, `.data`, the static initialisers, every own function's bytes and the own order the
    same. The original's Gangs.obj has only Camera.h's initialiser (850cc0) and the Gang array's (850ce0, 856760), so
    only headers that bring handlingMgr.h or audio entities (Vehicle.h and its kind, AudioEngine.h, Events.h,
    SaveStructures.h) are ruled out.
  - Under E1, ChooseGangPedModel needs ex above 0xbdb1. Physical.h (0xc6b8), Object.h (0xc8f3), PedIntelligence.h
    (0xc7e4), Ped.h (0x13529), PlayerPed.h (0x139a2) and the Task headers reach it. Entity.h (0xb4f6) and the model
    info headers don't.
  - Gangs.cpp's functions aren't count-fragile: no header changed their bytes.
- **ClothesBuilder.cpp:** libGTASA's file table for it has no Ped.h, PlayerPed.h or Physical.h either. Ped.h,
  PlayerPed.h and PedIntelligence.h ahead of OctTree.h are enough (IncludeAlpha 0x11dff with Ped.h); Physical.h and
  Object.h (0xb38f, 0xb5ca) aren't. PreprocessClothesDesc's switch table labels are renumbered by any added symbol, but
  its bytes stay the same.

Any of these would be an include chosen for its IL, with no evidence for which one. The rules call that an invented
form, so it isn't landed untagged.

## E2, for the maintainer's ruling

- precompiled.h: Streaming.h moved from after TxdStore.h to after entryexits.h. The move keeps every unit's symbol
  count. Backing: the original's copy order in IplStore.obj (19 → 11), pathfind.obj (7 → 4), script7.obj (2 → 1) and
  CustomCarEnvMapPipeline.obj (2 → 0). This is pco's "TxdStore.h and Streaming.h later", one step further.
- Gangs.cpp: `#include "Ped.h"` after Camera.h. ClothesBuilder.cpp: `#include "../Peds/Ped.h"` ahead of OctTree.h.
  With them, ChooseGangPedModel and PreInstanceClump are in place, and so are ClothesBuilder's two leading copies.
- Nothing else in the game gets worse. The only other change is AnimManager.obj's held GetAnimation: the `uint` one
  for the `const char *` one, still 1.
- The question is whether includes that only supply IL, with the header picked from the ones that fit, can go in
  (as FAKEMATCH under a cleanup issue, or with a ruling). If they can, E2 builds and matches as is. If not, the
  Streaming.h move alone (E1) costs 2 own functions and 8,305 image bytes, and it isn't worth that.
- Not measured: Streaming.h after shopping.h or later (+0x536f), which breaks shopping.obj's bound. IplStore's other
  half isn't solved by E1 or E2: the 0x9485 of IL between Placeable.h's GetPosition and script.h's GetMissionEntities
  has to fit between matrix.h's GetTranslate and Streaming.h's GetStatus in the `.pch`. That's 0x6afb under E1, and
  no order of our list reaches it. That is the "maths early" half (uil2, pch7).

## Kit

scratchpad/gng/, backed up to ~/.cache/gtasa-maintainer/gng/:
- `scan.py`: variants of one unit compiled through il-dump. Per variant it gives a function's ex offset, `.bss`,
  `.data`, the static initialisers, the own order and the own bytes, with jump-table label names masked.
- `mkv.py`: one include added per variant, with `--before=` for the line to put it ahead of.
- `pchoff.py`: the `.pch` offsets of Streaming.h's records for each place in the list.
- `order.py`, `dies.py`, `closure.py`, and `p_ee.h` (E1's list).
- `apply_ped.py` and `eep.diff` (E2's two include lines).

This entry changes only docs/.
