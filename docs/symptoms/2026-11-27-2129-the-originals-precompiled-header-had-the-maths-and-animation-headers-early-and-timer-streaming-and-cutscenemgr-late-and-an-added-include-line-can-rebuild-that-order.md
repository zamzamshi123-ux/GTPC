# The original's precompiled header had the maths and animation headers early and Timer, Streaming and CutsceneMgr late, and an added include line can rebuild that order

Family: tools

**Symptom:** a unit's copies of precompiled inlines come out in a different order from the original's, and you want
to know which way to move a header in precompiled.h. pco's fit of the precompiled copies against each other
([11-26-1438](2026-11-26-1438-the-originals-precompiled-inline-copies-fit-one-pch-order-but-ours-cant-take-all-of-it-because-our-units-il-is-shorter.md))
gives one order, and pchc's bounds
([11-27-1142](2026-11-27-1142-a-precompiled-copys-place-in-the-original-bounds-its-pch-offset-by-the-units-records-around-it-and-no-list-meets-every-units-bounds.md))
conflict across units, as our units' own IL differs from the original's
([11-27-1736](2026-11-27-1736-the-precompiled-copies-bounds-are-the-units-il-not-the-pchs-so-no-pch-content-change-meets-more-than-half-of-them.md),
[11-27-1923](2026-11-27-1923-a-header-whose-precompiled-copies-lead-every-object-gives-only-lower-bounds-so-a-units-fitted-shift-is-a-minimum-not-its-il-difference.md)).

**Try:** count a second kind of evidence, the direction of each precompiled copy against the unit's own functions, and
read it with the fit. pco (#3750 7223524340) took cen5's pch-merge and pch-hold rows on 87a1aff91: a header whose copies
we have early, relative to the unit's own records, had a later `.pch` offset in the original than in ours, and the
other way round.

| later in the original | earlier in the original |
|-|-|
| Streaming.h 16 of 17 rows (IplStore 8, script10, script11, script4, pathfind 2, AEPedSpeech, FileLoader_overlay) | Rect.h 14 of 14 (IplStore 8, entryexits 4, Entity, QuadTree) |
| Timer.h 10 of 10 (carai 3, carctrl, record, script, script5, AERadioTrackManager, Entity, Physical) | Vector2D.h 12 of 12 |
| CutsceneMgr.h 6 of 7 | AnimBlendHierarchy.h 8 of 9 |
| weather.h 3, specialfx.h 3, Draw.h 2, entryexits.h 2, shopping.h 2 of 3 | matrix.h 5, Quaternion.h 5 of 6, Vector.h 4 of 5, CompressedFloat.h 4 |
| tag.h, stuntjump.h, Renderer.h 1 each | AESoundManager.h 4 of 6, AnimBlendAssocGroup.h 3 of 5, Maths.h 2, AnimBlendSequence.h 2 |

Both kinds agree: the original's `.pch` had the maths headers (Maths, Vector, Vector2D, Rect, matrix) and the animation
chain (Quaternion, CompressedFloat, AnimBlend*) early, and Timer.h, Streaming.h, CutsceneMgr.h and the gameplay
headers late. Read the direction rows as bounds on a header's offset, not as a list.

- **What landed** (#4271, pco): precompiled.h names `#include "Game/Maths/Quaternion.h"` right after color.h (main's
  precompiled.h:33), with the copies cited at :18-25. Quaternion.h was already precompiled through AnimManager.h, whose
  include of it becomes a repeat, so no header joins or leaves the `.pch`, and it sits after Vector.h and before
  AESoundManager.h, so it crosses neither of the `.pch`'s keys. seq3 534 → 527, 4 pairs fixed and 0 reversed:
  script10's `~CQuaternion`/Set at 46a290/46a2a0 ahead of CEntity::GetType 46a2c0, VehicleModelInfo's CQuaternion()
  4c7390 ahead of GetClump 4c73a0 (both at the original's addresses), and ColStore's and streaming's pairs in order but
  0x10 and 0x20 early.
- **Check the preprocessed stream** (aud112, #3750 7224353397, aud83's clang `-E` setup with deps/vc7's include headers
  and `-fms-compatibility-version=13.00 -D_MT -D_CPPUNWIND`): the same 57 files and the same 1640 macros (`-dM`), and only
  a 147-line block moves, Quaternion.h with the rtquat.h and rtquat.rpe it pulls in. With that block taken out the two
  streams are identical line for line. Every `#pragma pack` push/pop is balanced inside its own header, and the block
  lands after rwcore.h's pop, at the default pack, with no statics. Every symbol outside `.text` kept its address, and
  `.bss` is 240 of 240.
- **What it is.** An added line that rebuilds the order, the same kind as #4017 (matrix.h) and #4193 (color.h), both
  merged. It isn't a `.cpp` include change, and nothing a unit includes changes. There's no direct evidence for it and
  can't be: Android has no precompiled header, libGTASA was built per unit without one, and Quaternion.h has no
  statics for the `.bss` to show. The original's copies put Quaternion.h's IL ahead of TxdStore.h's and Streaming.h's,
  which another early header the original listed could also give, so the line is the simplest text that gives the
  order. If precompiled.h should name only the headers the `.bss` proves (decompiling.md's list), this line, matrix.h's
  and color.h's need one decision from the maintainer.
- **What blocks the rest** (pco's trials on 87a1aff91, base own 18, seq3 588, full builds; all but v1 and v2 match):

  | trial | own | seq3 | why |
  |-|-|-|-|
  | AnimManager.h ahead of Streaming.h (t4) | 19 | 571 | Gangs' last function ChooseGangPedModel waits on CStreaming::HasModelLoaded once more than Quaternion.h's IL is ahead of Streaming.h (all of AnimManager.h, or CompressedFloat.h with Quaternion.h, q2: own 19). The original's Gangs IL there was longer, and Android's Gangs.cpp has our 5 includes, so every Streaming-later move (16 rows; t4 alone takes IplStore 24 → 19) needs a backed include or definition in Gangs.cpp first |
  | TxdStore.h after CutsceneMgr.h (t5) | 20 | 592 | ClothesBuilder's ConstructTextures and PutOnClothes wait |
  | Timer.h after matrix.h (t6) | 56 | 623 | 25 units held (TaskBasic 8, TaskCar 6, TaskFlee 5, TaskGoTo 5, ...) |
  | Draw.h after Streaming.h (u3) | 27 | 579 | holds |
  | Rect.h and Vector2D.h after color.h (v1), or Rect.h before specialfx.h (v2) | | build differs | AEPoliceScanner's 4e6f60 differs by 8 bytes (the AESoundManager.h key): needs a backed payment beside the move |

  TaskPartner's CTaskComplexWaitForPed::ControlSubTask bounds Timer.h from the other side: it waits on
  GetTimeInMilliseconds once Clock.h's IL is ahead of Timer.h. Of the Quaternion.h places on 87a1aff91 (seq3 588), after color.h (q4) gave 581, ahead of Streaming.h (q1)
  582 and right after matrix.h (q3) 586, all with own 18; q4, re-measured on b747ec54c, is the one that landed.

Kit: `fm/pco/r8/kit` (trial.sh, batch1.sh, batch2.sh, sum.py, odiff.py, pairreg.py, meas.sh, gates.sh), with
`fm/pco/kit`'s fit.py and setorder.py; aud112's `fm/aud112/pp` has the two preprocessed streams.
