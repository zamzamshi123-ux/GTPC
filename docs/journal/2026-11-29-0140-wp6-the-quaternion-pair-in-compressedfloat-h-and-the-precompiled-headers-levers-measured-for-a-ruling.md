# 2026-11-29: #3751 (wp6) the quaternion pair in CompressedFloat.h, and the precompiled header's other levers measured for a ruling

**Asked (maintainer, 2026-11-29):** cpo5's WP6 (#3751 comment 7247668382). Lever 1: move CompressQuaternion and
DecompressQuaternion to CompressedFloat.h, their home in libGTASA's DWARF, and land it if every count window and `.bss`
hold. Levers 2-4 change what units precompile, so build and measure them but don't land them: handy.h's and
2DEffect.h's bodies in precompiled.h, a maths-only header for the `epch` units, and Timer.h later. Bring back copies,
own functions, image bytes, `.bss` and count rooms.

**Answer:**
- **Lever 1 is landed** (this PR). On main 754165572:
  - copies out of order (seq2) **230 → 228**: AnimBlendNode.obj's CompressQuaternion and DecompressQuaternion;
  - own functions out of place 9 → 9;
  - LINK 7 image **88,842 → 88,762** bytes differ (patched **85,938 → 85,858**);
  - `.bss` the same in all 473 objects, every function's bytes the same, and every gate passes.
- **Lever 2 (handy.h, 2DEffect.h precompiled): no.** At every place tried it breaks the bytes of 2 to 5 count-fragile
  functions and puts more copies out of order. The rows it was meant for (2dEffect.obj's held run, handy.obj's
  GETANIMHIERARCHYFROMATOMIC, ModelInfo's DESTROYATOMIC) don't move.
- **Lever 3 (a maths-only third header): -4 copies, -571 bytes, for 3 units.** It would need the user's ruling, as
  #4346 did. Nothing of it is in this PR.
- **Lever 4 (Timer.h later): no.** It frees 7 to 9 copies but puts 30 to 40 own functions out of place.

## Lever 1: what changed

- **src/Game/Collision/CompressedFloat.h:** the pair, with Android's bodies, right after DecompressNormalFloat, as
  libGTASA's DWARF orders them (CompressedFloat.h:104, :112). It also includes Quaternion.h for QuaternionData, as the
  DWARF's include list has it.
- **src/Game/Animation/AnimBlendSequence.h:** the pair is gone from it.

AnimBlendNode.cpp is a NO_PCH unit. It now reads the pair before AnimBlendSequence.h's DecompressAnimTranslationFloat
and DecompressAnimTranslationVector, so their copies come out in the original's order (4cfa30-4cfb10). In the
precompiled header, Quaternion.h is in the list ahead of AnimManager.h, which brings CompressedFloat.h, so the include is
a repeat there.

**Count rooms:** il-dump.py gives the same symbol numbers before and after in all the fragile units: carctrl's
GenerateOneRandomCar 14081, LoadAndPlaySpeech 21621, PedGroup's AllocateDefaultTasks 41707,
ComputePotentialPedCollideResponse 13612, GetControllerSettingTextKeyBoard 68982 and LoadHandlingData 18240. So the
change costs 0 symbols everywhere. `count-windows.py --shifts -4:4` gives carctrl 42f3c0 -4..+4 and 430050 -4..+3,
AEPedSpeech 4e4840 -4..+4, PedGroup 5f8180 -0..+4, EventHandler 4c2610 -4..+4, ControllerConfig 52fe10 -0..+4 (shifts
-3 and -1 also differ) and Init_overlay 5bd830 -4..+4.

CustomBuildingDNPipeline's two CompressTranslationFloat8 rows don't move.

## Method

- **Per unit:** pcho's `evall2.py`/`ev2.py`/`cmpev.py` on all 360 game units, in a copy of main made with
  `git archive`. The base run reproduces main's 230 copies. Lever 2's and 4's headers were given with
  `GTASA_PCH_FILE`. Lever 3's were given as the text of precompiled_empty.h, on the 33 NO_PCH and EMPTY_PCH units, with
  and without NO_PCH_UNITS moved under it.
- **Whole game:** cpo5's `measure.sh` runs a full build.py, seq2, `link7.py --compare`, `build.py --link-only --link7`,
  bssdump.py and an ld relink. Lever 3 was run as a third header in a scratch copy of build.py.
- Kit and results: ~/.cache/gtasa-maintainer/wp6/.

## Lever 2: handy.h's and 2DEffect.h's bodies precompiled

handy.h was inserted after the n-th include of precompiled.h (0 = first). Totals are over the 360 units, own/copies,
against main's 7/230. "bytes" counts own functions whose bytes change:

| handy.h after | own | copies | bytes |
|-|-|-|-|
| (top) | 29 | 234 | 2 |
| matrix.h (5) | 11 | 232 | 2 |
| Quaternion.h (7) | 11 | 234 | 2 |
| TxdStore.h (8) | 9 | 235 | 2 |
| AnimManager.h (9) | 10 | 235 | 2 |
| specialfx.h (12) | 10 | 235 | 2 |
| CustomCarEnvMapPipeline.h (16) | 12 | 235 | 2 |
| entryexits.h (18) | 12 | 236 | 2 |
| Streaming.h (19) | 12 | 235 | 2 |
| loadingscreen.h (23, last) | 12 | 235 | 2 |

- The two broken functions are the same at every place: PedGroup's AllocateDefaultTasks (5f8180) and StencilShadows'
  RenderStencilShadowVolumes.
- The copies lost are ModelInfo.obj's and ClumpModelInfo.obj's own (1 to 3) and shopping's 1. loadingscreen's two own
  functions are held again. AnimManager loses 1 or 2 own functions.
- 2dEffect.obj and ModelInfo's DESTROYATOMIC copy don't change at any place. handy.cpp is in NO_PCH_UNITS, so the
  header's place in the list can't reach its GETANIMHIERARCHYFROMATOMIC row.

2DEffect.h (which brings MemoryMgr.h and handy.h with it), after AnimManager.h (9): own 11, copies 242; after weather.h
(16) and last (23): own 15, copies 240 and 239. At all three, 5 functions' bytes are broken (Camera's Process_DW_BirdyCam and Process_DW_CamManCam, Stats' ConstructStatLine,
AEPoliceScanner's FinishedPlayingScannerDialogue, PedGroup's 5f8180). The ModelInfo units lose 1 to 3 own functions.

## Lever 3: a third, maths-only header

Per unit, the 33 units' own/copies (only the units where some header changes them; for
AnimBlendNode, the runs with NO_PCH_UNITS moved under the header):

| unit | main | matrix.h | Maths+Vector | Maths+Vector+Vector2D+matrix | Timer+matrix | first 5 of precompiled.h |
|-|-|-|-|-|-|-|
| IplStore | 0/9 | 0/8 | 0/8 | **0/7** | 0/8 | 0/8 |
| Collision | 0/3 | 0/2 | 0/5 | **0/2** | 0/3 | 0/3 |
| AnimBlendNode (NO_PCH) | 0/3 | 0/2 | 0/2 | **0/2** | 0/2 | 1/2 |
| carctrl | 0/11 | 0/12 | 0/12 | 0/11 (swap) | 0/13 | 0/15 |
| Physical | 0/1 | 0/3 | 0/3 | 0/3 | 0/4 | 0/4 |
| fluff | 0/0 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 |
| AnimBlendUpdate | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 (the first 7: 0/4) |

- Moving all of NO_PCH_UNITS under a maths header costs 6 own functions or more: AEFrontendAudioEntity's AddAudioEvent,
  AETwinLoopSoundManager's two, and Quaternion.cpp's three.
- With Maths.h, Vector.h, Vector2D.h and matrix.h, IplStore's CMaths::Min, CVector() and CVector2D(CVector) come in,
  but its CPlaceable::GetPosition goes out. Collision's CPlaceable::GetMatrix and AnimBlendNode's InitSlerp come in.
  carctrl swaps GetUp for CPlayerInfo::GetLastTargetVehicle. Physical's CMatrix::Rotate doesn't come in with any of
  them, and Physical and fluff lose copies with all of them.

So the measured form is a third header with those four maths headers, for IplStore.cpp, Collision.cpp and
AnimBlendNode.cpp only. They'd leave EMPTY_PCH_UNITS and NO_PCH_UNITS. As whole builds (a third header in a scratch
build.py, the same `/Yc` of PCH_UNIT as the empty one):

| | copies | own | image differs | patched | `.bss` |
|-|-|-|-|-|-|
| main 754165572 | 230 | 9 | 88,842 | 85,938 | |
| maths header for the 3 | 226 | 9 | 88,496 | 85,592 | same (473) |
| lever 1 (this PR) | 228 | 9 | 88,762 | 85,858 | same |
| lever 1 + maths header for the 3 | **224** | 9 | **88,191** | **85,287** | same |

- On top of lever 1, AnimBlendNode comes to 0 copies out of order (3 → 0): lever 1's pair and InitSlerp.
- Every build matches, and the ld relink matches.
- No count-fragile unit is among the three. The precompiled header of every other unit is unchanged, so their symbol
  numbers are main's.
- What the original's `.pch` held for these units isn't known. It had the maths headers' bodies, but neither Placeable.h
  nor what IplStore reads after them: GetPosition goes out of order.

wp4 (#3751, include lines) has IplStore.cpp, Collision.cpp and carctrl.cpp in its package. A ruling for lever 3 should
be measured again after wp4's PR.

## Lever 4: Timer.h later

Timer.h moved from first in the list (per unit, against main's 7 own and 230 copies):

| Timer.h right after | own | copies |
|-|-|-|
| AnimManager.h | 38 | 221 |
| CutsceneMgr.h | 37 | 221 |
| Streaming.h | 47 | 222 |
| loadingscreen.h (last) | 47 | 223 |

- The copies that come in are AnimManager's 5, carai's 2, script12's 2, cheat's 2, script's 1 or 2, entryexits' 1, and
  AEStaticChannel_PC's, AERadioTrackManager's and record's 1 each. AEStaticChannel_PC is anc's lead.
- The own functions held are TaskCar's 6, TaskFlee's 5, TaskGoTo's 5, messages' 8 (after Streaming.h), and 2 each in
  Clock, Frontend_PC, Radar, lights and taskallocator.

That's wp1's result less TaskBasic's 8, which #4346 took out of the list's reach. No bytes change and `.bss` is the
same, but 30 or more own functions out of place cost far more than 9 copies gain. The original's Timer.h was early, as ours is.
