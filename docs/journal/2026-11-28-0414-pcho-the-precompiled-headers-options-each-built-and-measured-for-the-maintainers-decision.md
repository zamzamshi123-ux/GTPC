# 2026-11-28: #3751 (pcho) the precompiled header's options, each built and measured, for the maintainer's decision

**Asked (maintainer, 2026-11-28):** the precompiled header's order and contents are the biggest block left before LINK
7.0 links the exe from sources alone. Build and measure 3 to 5 distinct options on current main (as is; the best list or
order by the copies' bounds; more headers out, as #4288 took the audio headers out; more units without it; anything
else the evidence suggests). For each, give copies out of order, own functions out of place, `.bss`, the
count-fragile functions and payments, the LINK 7 image and `link7.py --compare`, the backing, and what it needs ruled.
A measurement job: a PR only for a clear, backed win.

**Answer:** no header list or order is a win. Every order change trades copies for held own functions, and the LINK 7
image gets worse each time. A header out of the precompiled header helps the copies and the image, but the `.bss`
contradicts every such header except weather.h, and each one needs a count payment. The one clear win is two more
units without the precompiled header (option D), which the npch rule already covers.
It's in its own pull request, #4304.

## The options

All on main 9c3c8c3c4. Each row is a full `build.py`, then cpo2's seq2 (copies and own functions out of order, in
LINK's object order), `link7.py --compare` (`.text` in place) and `build.py --link-only --link7` (image bytes that
differ, compact and patched). `.bss` is bssdump.py over all 473 objects against main's, and the objects laid out as the
original's (`link7.py --compare`).

| option | build | copies out of order | own out of place | `.text` in place | LINK 7 image, bytes differ (patched) | `.bss` | counts |
|-|-|-|-|-|-|-|-|
| A: as is | matches | 422 | 18 | 0x3f818b | 225,236 (223,194) | 240 of 240 objects | - |
| B1: entryexits.h right after AnimManager.h | matches | 420 | 18 | 0x3f7d2d | 226,662 (224,622) | same | 0 (a move keeps every count) |
| B2: Streaming.h last | matches | 409 | 20 | 0x3f63cf | 232,871 (230,831) | same | 0 |
| B3: Streaming.h after CutsceneMgr.h, entryexits.h after Quaternion.h | matches | 410 | 24 | 0x3f5a65 | 234,459 (232,651) | same | 0 |
| B4: the bounds' fit (maths and AnimManager.h first, Streaming.h and Timer.h late) | matches | 427 | 99 | 0x3bbfc3 | 494,152 (490,559) | Radar.obj differs | 0 |
| C1: weather.h out | ld's exe: 115 bytes differ | 419 | 18 | n/a (needs a matching link) | 223,463 (221,421) | same | -166 (= -38 mod 64): AEPoliceScanner, ControllerConfig, PedGroup, Stats, carai flip |
| C2: Streaming.h out | ld's exe: 838 bytes differ | 402 | 18 | n/a | 205,726 (202,616) | streaming.obj's 6 Streaming.h statics move behind 12 others | -550 (= -38 mod 64): AEPoliceScanner, Camera, ControllerConfig, PedGroup, Stats flip |
| D: AnimBlendNode.cpp and AEFrontendAudioEntity.cpp without the precompiled header | matches | 416 | 17 | 0x3f9cc5 | **218,579 (216,537)** | same | 0 (neither unit is count-fragile) |

- **A, as is.** cen.py splits the 422: 134 are precompiled copies merged at another place (pch/x-hdr 111, pch/x-own 20,
  pch/same-hdr 3), 74 are the stub runs (streaming 41, script 25), and inc3 counts 61 of the own-header rows as
  crossing precompiled copies. So the precompiled header touches at most about 270 of them.
- **B, the list's order.** Measured first per unit (every game unit compiled under the list, below), then the best
  ones in full. Every move that helps the copies holds own functions to the end of some unit, as pch5's offset rule
  says: B2 holds CGangs::ChooseGangPedModel and ClothesBuilder's PutOnClothes and PreInstanceClump (pco's note in
  precompiled.h); B1 frees loadingscreen's RenderSplash and DisplayNextSplash but holds two of CustomCarEnvMapPipeline's
  and weather.cpp's GetWaterFogIntensityPercent copy. The image follows the held functions, not the copies: B2's 13
  copies fewer still cost 7,635 bytes. B4 is pchc's and pch7's bounds fit, built: 81 own functions more. It confirms
  pch7: the bounds are about the units' own IL, and the list can't meet them.
- **C, headers out.** Each of the 23 entries was taken out on its own (per unit, below). Eighteen of them lose their own
  unit's `.bss` order, which is pchbss's evidence that they were precompiled: Timer.h (Timer.cpp 0 to 5 out of place),
  Clock.h, FileMgr.h, Draw.h, TxdStore.h, Streaming.h (6), AnimManager.h, Renderer.h, CutsceneMgr.h (5), specialfx.h,
  pointlights.h, CustomCarEnvMapPipeline.h, tag.h, entryexits.h (4), shopping.h, ColStore.h, stuntjump.h and
  loadingscreen.h. matrix.h, color.h and Quaternion.h keep the `.bss` but come out worse (ord2's and pco's evidence for
  their places). That leaves weather.h and PC_PlantsMgr.h, whose `.bss` says nothing:
  - weather.h out (C1): 3 copies fewer (TaskBasic 2, Heli 1) and the image 1,773 bytes better, with 115 bytes of flipped
    count-fragile functions in it. Every unit's keys move -166 symbols, so it needs 38 backed declarations ahead of the
    keys (or 26 fewer), the payment aeh couldn't find for 4e6f60 (no `.pch` declaration PC lacks is left).
  - PC_PlantsMgr.h out: 1 copy more, -195 symbols. Not built.
  - Streaming.h out (C2) is what the copies want most: 20 fewer (AnimManager 8, IplStore 3, pathfind 3), no own function
    held, the image 19,510 bytes better. But streaming.cpp's `.bss` then has ms_streamingBufferSize,
    ms_pStreamingBuffer, ms_numModelsRequested, ms_aInfoForModel, ms_disableStreaming and
    CStreamingInfo::ms_pArrayBase (the statics Streaming.h's inlines read) after 12 of its other statics, where the
    original has them ahead of those (8e4ca8-8e4cc0, 9654b0/b4). That's the `.bss` evidence the precompiled header was
    built on, so C2 can't be had without giving that evidence up, and its payment is the same 38 as C1's.
- **D, more units without it.** One compile of every unit with `GTASA_PCH=0`, against main, unit by unit. Only three
  come out closer and keep their bytes and `.bss`. Two pass npch's test (no `.bss` at all, so `/Yu` can't be proven
  either way, as for npch's units):
  - AnimBlendNode.cpp: copies 9 to 3. CQuaternion's Copy, Scale and operator=, DotProduct, and AnimBlendKeyFrame.h's
    DecompressAnimTranslation* come out in place (they're precompiled through AnimManager.h's closure, and its own IL
    is short of them).
  - AEFrontendAudioEntity.cpp: own 1 to 0. AddAudioEvent comes out in place, one of aeh's three (it waited for the
    unit's CAESound() copy).
  - QuadTree.cpp comes out 5 copies better and 2 own functions worse (InSector, ForAllMatching), so it doesn't pass.

  Built together (D): copies 422 to 416, own 18 to 17, `.text` in place +0x1b3a, the image 6,657 bytes better, the
  same bytes everywhere and the same `.bss`.

## What each needs from the maintainer

- **A:** nothing. It's where the copies' bounds say the list can't go: the remaining precompiled copies are the units'
  own IL (pch7), each unit's to fix with backed bodies and includes.
- **B1 to B4:** no rule, but none of them meets "own functions stay at 18 and the image improves". B1 is the only
  move with no own-function cost; its image is 1,426 bytes worse. Not recommended.
- **C1:** a 38-symbol backed payment (none known), or a ruling that weather.h's count can be paid some other way.
- **C2:** a ruling that streaming.cpp's `.bss` order may be given up (6 symbols), the same 38-symbol payment, and a
  revision of the `.bss` evidence the precompiled.h list stands on. Not recommended. It does say that the original's
  units, other than streaming.cpp, parsed far more of their own IL ahead of Streaming.h's inline bodies than ours do,
  which is pch7's finding again from the other side.
- **D:** the two entries under the existing npch exception (each with its evidence, as the rule asks). Pull request
  #4304: on main 824aea446, copies 408 → 402, own 18 → 17, the image 224,777 → 218,120 (patched 222,734 →
  216,077), every gate passing.

**Recommendation:** D now. Keep the list as it is (A). Leave B and C unless the maintainer rules on C2's `.bss`.

## Per-unit measurements (scratch, every game unit compiled)

`evall2.py` compiles all 360 game units under a header given by `GTASA_PCH_FILE` (or `GTASA_PCH=0`) and gives each
unit's own functions and copies out of its LIS against the original's addresses, its `.bss` order (and how many
symbols are out of the original's order, through origbss.py's addresses), and every own function's bytes. Totals
against main's 16 own, 422 copies, 13 `.bss` symbols out of order:

| list | own | copies | `.bss` out | units whose `.bss` changes | functions whose bytes change |
|-|-|-|-|-|-|
| nothing precompiled (`GTASA_PCH=0`) | 231 | 405 | 1,431 | 264 | 4 (5 units don't compile) |
| an empty header (`/Yu`) | 231 | 405 | 63 | 22 | 4 |
| Timer.h after Streaming.h | 54 | 422 | 13 | 0 | 0 |
| Timer.h last | 63 | 419 | 13 | 0 | 0 |
| Streaming.h after CutsceneMgr.h | 18 | 417 | 13 | 0 | 0 |
| Streaming.h last (B2) | 18 | 409 | 13 | 0 | 0 |
| AnimManager.h after Quaternion.h | 20 | 419 | 13 | 0 | 0 |
| entryexits.h after Quaternion.h | 21 | 413 | 13 | 0 | 0 |
| entryexits.h after AnimManager.h (B1) | 14 | 420 | 13 | 0 | 0 |
| entryexits.h after TxdStore.h, Streaming.h last | 18 | 407 | 13 | 0 | 0 |
| Rect.h after matrix.h | 21 | 421 | 13 | 0 | 0 |
| maths first (matrix.h, Rect.h, Quaternion.h) | 83 | 430 | 13 | 0 | 0 |
| the bounds' fit (B4) | 92 | 427 | 13 | 0 | 0 |
| Streaming.h out | 16 | 402 | 19 | 1 | 7 |
| Timer.h out | 16 | 417 | 18 | 1 | 1 |
| Draw.h out | 16 | 417 | 13 | 1 | 2 |
| AnimManager.h out | 28 | 411 | 14 | 1 | 1 |
| weather.h out | 16 | 419 | 13 | 0 | 5 |
| matrix.h out | 169 | 467 | 13 | 0 | 0 |

The other single headers out (Clock.h, FileMgr.h, TxdStore.h, Renderer.h, CutsceneMgr.h, specialfx.h, pointlights.h,
PC_PlantsMgr.h, CustomCarEnvMapPipeline.h, tag.h, entryexits.h, shopping.h, ColStore.h, stuntjump.h,
loadingscreen.h, color.h, Quaternion.h) are each at most 1 copy better and up to 9 worse, and all but PC_PlantsMgr.h,
color.h and Quaternion.h change their unit's `.bss`. (The first two rows' base is 417 copies: 5 units don't compile
without the header.) pchc's bounds on main: ok 83, late 96, early 104 of 283; under B3 they're
88 / 105 / 90.

## Next

- D's pull request, #4304.
- The precompiled copies stay the units' own IL (pch7, uil): per unit, backed bodies and includes ahead of the first
  precompiled caller. AnimManager.cpp's 8 copies, IplStore's and pathfind's are where Streaming.h's bodies are ahead of
  the unit's own IL (C2's gains), the first places to look.
- Kit: scratchpad/pcho/, backed up to ~/.cache/gtasa-maintainer/pcho/ (`evall2.py`, `ev2.py`, `cmpev.py`,
  `droptab.py`, `mkpch.py`, `apply.py`, `origbss.py`, `measure.sh`, the lists in `pch/`, `evsummary.txt` and the
  measure logs).

This entry changes only docs/.
