# 2026-11-28: #3750/#3751 (pcho) AnimBlendNode.cpp and AEFrontendAudioEntity.cpp without the precompiled header

**Asked (maintainer, 2026-11-28):** measure the precompiled header's options for a decision (the options are in pcho's
other entry, 2026-11-28-*-pcho-the-precompiled-headers-options-*). Open a pull request only for a clear, backed win.
One option is: more units without the precompiled header, under the npch exception (#3750, maintainer 2026-11-25), each
with its evidence.

**Answer:** two more units go on build.py's NO_PCH_UNITS. They pass npch's test: without the header their functions
come out closer to the original's order, every function keeps its bytes, and the `.bss` is the same (neither has a
`.bss` symbol).

| main 824aea446 | copies out of order | own functions out of place | `.text` in place | LINK 7 image, bytes differ (patched) |
|-|-|-|-|-|
| before → after | 408 → **402** | 18 → **17** | 0x3f82d2 → **0x3f9e0c** | 224,777 → **218,120** (222,734 → 216,077) |

`.rdata` (324 of 331 objects laid out as the original's), `.data` (217 of 217) and `.bss` (240 of 240; bssdump.py over
all 473 objects, the same order as main) are as on main.

## The two units

- **AnimBlendNode.cpp:** its copies come out 9 → 3. CQuaternion's Copy, Scale and operator=, DotProduct and
  AnimBlendKeyFrame.h's DecompressAnimTranslationFloat and DecompressAnimTranslationVector come out in place. They're
  precompiled through AnimManager.h's closure (AnimBlendHierarchy.h, AnimBlendSequence.h, AnimBlendKeyFrame.h,
  CompressedFloat.h), and the unit's own IL is short of their offsets. InitSlerp, CompressQuaternion and
  DecompressQuaternion stay out, as with the header. Its own functions are in place either way.
- **AEFrontendAudioEntity.cpp:** its own functions come out 1 → 0. CAEFrontendAudioEntity::AddAudioEvent comes out at
  its place, ahead of UpdateParameters. It's one of aeh's three (#4288), which waited for the unit's CAESound() copy.

## How they were found

Every game unit was compiled with `GTASA_PCH=0` (scratch `evall2.py`, on 9c3c8c3c4) and compared unit by unit with main
by its own functions and copies against the original's addresses, its `.bss` order and every own function's bytes. Only
three units come out closer, keep their bytes and keep their `.bss`. The third, QuadTree.cpp, comes out 5 copies better
and 2 own functions worse (InSector and ForAllMatching wait), so it isn't added. The others either come out worse or
lose the `.bss` order the original's `/Yu` gives them.

Neither unit is count-fragile, and nothing else compiles differently, so the count windows are main's.

## Changed

- tools/build.py: the two entries in NO_PCH_UNITS, with their evidence.
- ide/vs2002/game.vcproj: `gen-ide.py`'s "Not Using Precompiled Headers" for both.
- docs/decompiling.md: the npch paragraph names them, and QuadTree.cpp as tried.

Gates: see the pull request.
