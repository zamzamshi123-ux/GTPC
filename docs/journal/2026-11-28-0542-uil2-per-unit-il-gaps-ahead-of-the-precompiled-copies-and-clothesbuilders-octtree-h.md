# 2026-11-28: #3751 (uil2) the per-unit IL gaps ahead of the precompiled copies, and ClothesBuilder's OctTree.h

**Asked (maintainer, 2026-11-28):** the final build comes from the sources and the original tools only. pcho (#4305)
found that no change to the precompiled header's list helps, and that the copies left are about each unit's own IL.
Per unit, starting with AnimManager, IplStore and pathfind (then streaming and carctrl), measure the unit's own IL
ahead of each precompiled copy against what the original's placement implies, find which of its own bodies,
declarations or includes make it longer or shorter, and fix that with backed changes.

**Answer:** none of the five has a unit-side cause that a backed change can fix. Each one's copies need two things
at once: the maths headers earlier in the `.pch` and Streaming.h (or Timer.h, FileMgr.h) later, by more than any of
the unit's own headers could make up. Gangs.cpp then turns out to be the unit that pins Streaming.h where it is.
- **Landed:** one include line, in ClothesBuilder.cpp, which the search below turned up. It is backed by the
  original's copy order.
- **Numbers**, on main 53e5f2cc6 (after #4304 and #4307), then with this change:
  - copies out of order (cpo2's seq2): **391 → 390**;
  - own functions out of place: 17 = 17;
  - `.text` in place (`link7.py --compare`): 0x3fa1ad → 0x3fa1c4;
  - LINK 7 image, bytes that differ: **216,980 → 216,960** (patched 214,937 → 214,917);
  - `.bss`: bssdump.py finds 0 objects different of 473.

## Method

- **Records:** pchc's `gatherall.py` gives every `ex` record of a unit, own functions and the header inlines it parses
  itself (U), and the `.pch`'s (P).
- **The original's order:** the copies in the original's address order (`view.py`, plus a new `hseq.py` that groups
  runs by header). It is read against our offsets with pchc's `bounds.py`.
- **Holds:** pch5's `waits.py`, against our `.pch` and against pcho's lists.
- **Include moves, built:** a new `trypar.py` builds every single move of one include line in a unit. Each variant is
  a sibling file in the same folder, so the flags are the same, compiled 16 at a time. Each is measured as pcho's
  `ev2.py` measures: own functions out, copies out against seq2's original addresses, `.bss` order, own bytes. A
  unit's 200 to 1,000 variants take 25 seconds to 4 minutes.

## Per unit

| unit | copies out | the original's order (U = the unit's own IL, P = precompiled) | the gap, with our offsets | cause |
|-|-|-|-|-|
| AnimManager | 14, and GetAnimation(uint) held | AnimBlendAssocGroup.h (P), List.h's AddListLink (U), Quaternion.h's Invert (P), AnimBlendHierarchy.h ×8 (P), AnimBlendAssociation.h's three (U), AnimManager.h's CAnimBlock ×2 (P), then every own function | AddListLink needs at least 0x763c more IL ahead of it, but only ClearListLink (ex 0xe) comes before it. The own functions need at least 0x1940 more (AnimManagerReturnZero is at ex 0x75dc, CAnimBlock::SetName at `.pch` 0x8f1c) | not the unit. The run is a single parse: AnimBlendAssocGroup.h, then AnimBlendAssociation.h (List.h, then AnimBlendHierarchy.h, which brings in Quaternion.h), then AnimManager.h's own class. So in the original all of it was in one place, precompiled through AnimManager.h's closure ahead of Quaternion.h: the bounds' fit's "animation headers early". The best of the 210 single include moves is 13, and nothing backs it |
| IplStore | 19 | Rect.h ×7 (P), IplStore.h's GetSize (U 0x61f), Maths.h/Vector.h/Vector2D.h (P), CSimpleTransform (U 0xb03), CMatrix::GetTranslate (P 0x4ce8), CPlaceable::GetPosition (U 0x1bbd), … script.h's GetMissionEntities (U 0xb042), Streaming.h ×8 (P 0x6611-0x70ab), Ped.h's GetPedState (U 0x11f62) | The two bounds point opposite ways: at least 0x312b more IL ahead of Placeable.h's GetPosition, and at least 0x4a31 less ahead of the end of script.h. So the 0x9485 of IL between them (about 290 bodies) would have to be at most 0x1929 | not the unit. That IL is the inline bodies of Placeable.h, ColModel.h, Camera.h, BaseModelInfo.h, ModelInfo.h, Entity.h, WeaponInfo.h, Physical.h, Object.h and Building.h. libGTASA's DWARF has them inline too: of the ones some unit uses, Entity.h has 69, BaseModelInfo.h 37, WeaponInfo.h 30, Physical.h 30, Placeable.h 28, ColModel.h 21 and Camera.h 16. So it's two `.pch` places, matrix.h and Rect.h earlier and Streaming.h later. The best of the 994 single include moves is 17, and it changes `.bss` |
| pathfind | 7 | pathfind.h (U), RecipSqrt (P), Vector2D.h's MagnitudeSqr and `operator*=` (P 0xaa3b, 0xacec), Route.h's CNodeRoute::Clear and Add (U 0xa384, 0xa3f1), Streaming.h's RequestPathRegion (P 0x711b) | Vector2D.h's two need at least 0x6b7 more IL ahead of Route.h's records. RequestPathRegion needs at least 0x32d6 less | Route.h parses TaskAnims.h (0x5f60 of IL, 107 bodies) ahead of CNodeRoute. That include is backed: CPatrolRoute holds CAnimNameDescriptor by value, and the DWARF declares CAnimNameDescriptor in TaskAnims.h. So it's the same two places again. Route.h moved later gives 5 (bytes and `.bss` the same), but only by making up for Vector2D.h's place, so it isn't taken. The first three are pathfind.h's own member order (inc3) |
| streaming | 78 (ev2) | The copies come in runs between own functions (the stub passes), not merged by offset. The first run: maths and Vector.h (P) between ColModel.h, Camera.h and BaseModelInfo.h (U). Timer.h's GetTimeInMilliseconds (P 0x454) comes after BaseModelInfo.h's SetModelName (U 0x5759). Then PopCycle.h and population.h ×8 (U, ours at 0x1d31e and up), AnimManager.h's GetAnimationBlock (P), Entity.h ×8 (U 0x5ef9 and up), FileMgr.h ×2 (P), script.h (U 0x9d99), then Streaming.h ×8 (P) | Timer.h, FileMgr.h and Streaming.h need at least 0x5305, 0x65ed and 0x371b less IL, or later places. The maths copies need at least 0x1572 more ahead of ColModel.h | the same two `.pch` places. One thing is the unit's own: PopCycle.h's and population.h's copies want those headers parsed ahead of Entity.h. That is an include order (Android's list is sorted by path), not tried: 65 lines give 4,162 single moves, more than 20 minutes, so the run was stopped |
| carctrl | 17 | Debug.h's DebugLog (U 0x1081f), maths and matrix.h (P), ColModel.h's CBoundingBox (U 0x115b2), player.h's GetLastTargetVehicle (U 0x72), pathfind.h (U), … Timer.h's GetTimeStepInSeconds (P) after CPathFind::FindNodePointer (U 0x8bfb) | at least 0xa921 more IL ahead of player.h's first record (Vector2D.h's Magnitude; matrix.h's GetUp 0x4ba2), or the maths earlier. Timer.h needs at least 0x81d9 less | Debug.h's and ColModel.h's bodies come ahead of player.h, but player.h is first so that FindPlayerCoors keeps its symbol number (#1328, carctrl.cpp:1-4). That one waits on a count payment. The rest is the two places |

## Gangs.cpp pins Streaming.h

pcho's lists with Streaming.h later (after AnimManager.h, after CutsceneMgr.h, last) all help IplStore (19 → 11 to 14)
and pathfind (7 → 4), and some help entryexits, carctrl, Ped, script7 and script11. All of them hold
CGangs::ChooseGangPedModel, whose only precompiled callee is HasModelLoaded.
- On main, ChooseGangPedModel is at ex 0x6dde and HasModelLoaded at `.pch` 0x6bd8. That's 0x206 of room. The original
  has it in place, so Streaming.h can't have been more than 0x206 later than ours, unless Gangs.cpp's own IL ahead of
  it was longer.
- Under Streaming.h last, the deficit is 0x56e1. After AnimManager.h it's 0x39db.
- Gangs.cpp's IL is PedType.h, WeaponInfo.h, population.h, pathfind.h (through carctrl.h), Placeable.h, Camera.h and
  Gangs.h, 0x6862 bytes. Android's Gangs.cpp includes only five headers. Its CU's file table in libGTASA has
  no game header beyond those, Game.h and the maths headers (Android's build, so it says nothing about PC's own
  includes).
- So either the original's Gangs.cpp had at least 0x4800 more of its own IL ahead of ChooseGangPedModel, or IplStore,
  pathfind and streaming each had that much less ahead of their Streaming.h copies. No backed cause was found for
  either. ClothesBuilder's PreInstanceClump (0x3dcb under Streaming.h last), ColModel.cpp's GetTrianglePoint (on
  CompressedFloat.h) and ClumpModelInfo's CreateInstance hold under the same lists in the same way.

## ClothesBuilder.cpp (landed)

The original's ClothesBuilder.obj starts with Streaming.h's precompiled GetStreamingBuffer and GetStreamingBufferSize
(5a4110, 5a4120). Then come OctTree.h's COctTreeBase::IncludeAlpha (5a4130) and ~COctTreeBase (5a4140, ex 0x700d).
- Ours had IncludeAlpha at ex 0x17d, with OctTree.h as the second include, ahead of Streaming.h's records (0x6d40,
  0x6da1).
- The original's unit had therefore parsed more of its own IL ahead of OctTree.h. With OctTree.h after handy.h,
  IncludeAlpha comes after them and before ~COctTreeBase, as the original has it. ClothesBuilder's copies out go 1 → 0.
  Every earlier place leaves 1, and every later one gives 0 too.
- The move is in the same direction whether Streaming.h is where ours is or later.
- Android's include list is sorted by path, so its order isn't evidence.
- ClothesBuilder.cpp has no count-fragile function, and its own bytes and `.bss` are unchanged.

## The single-move search over other units (not landed)

`sweep.py` ran trypar.py over 16 of the 44 units that have copies out and 2-30 include lines. It was stopped there for
the gates. Units without a gain aren't listed.
- **AnimBlendUpdate:** AnimBlendClumpData.h after Camera.h takes it 4 → 2. Not taken: it puts AnimBlendClumpData.h's
  records after TaskAnims.h's, and the original has AnimBlendAssociation.h, AnimBlendClumpData.h and TaskAnims.h in
  that order. The real gap is AnimBlendNode.h's body ahead of the precompiled Quaternion.h and AnimBlendHierarchy.h:
  inc3's "animation headers early" again.
- **AudioEngine:** AEPoliceScannerAudioEntity.h first takes it 7 → 3, with the same `.bss`. Not taken: the object has
  no copy from that header, so the gain is a side effect of the offsets on ~CAudioEngine's member destructor passes,
  not evidence for the include.
- **Collision:** a TaskCar.h move takes it 7 → 4. Left alone: cpx has claimed Collision.obj's copies.

## Next

- The decision between the two `.pch` places (maths early, Streaming.h, Timer.h and FileMgr.h late) and Gangs.cpp's
  0x206 of room. Gangs.cpp, ClothesBuilder.cpp, ColModel.cpp and ClumpModelInfo.cpp are the units whose own IL would
  have to be longer for a later Streaming.h. Finding what they parsed is the lead.
- streaming.cpp's PopCycle.h and population.h ahead of Entity.h: a targeted `trypar.py --lines PopCycle,population`.
- carctrl's Debug.h and ColModel.h ahead of player.h, with a count payment for #1328.
- Kit: scratchpad/uil2/ (`trypar.py`, `sweep.py`, `hseq.py`, `byhdr.py`, `measure.sh`, `gates.sh`, and pcho's and
  uil's kits copied in), backed up to ~/.cache/gtasa-maintainer/uil2/.

Gates: see the pull request.
