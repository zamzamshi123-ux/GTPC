# 2026-11-25: #3750 (pch5) what a `/Yu` unit waits for, and what the `/Yc` unit can't change

**Asked:** find the game-wide cause behind pchm's 17 "empty precompiled header" units (40 functions) and the 99 held in
one build and not the other: what exactly a `/Yu` unit waits for when the `.pch` holds an inline's body, whether
anything the `/Yc` unit does (event.cpp above its `#pragma hdrstop`, `#pragma` options, how the `.pch` is made) changes
it, and any arrangement of precompiled.h and event.cpp that frees the 17 without breaking the rest.

**Answer:** the wait is a comparison of two file offsets, and the `/Yc` unit can't move either. Nothing in the build
changes. ([symptom](../symptoms/2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md))

**Baseline:** a6a3dcc0c (22e7d666d for the measurements), `matches`.

## Done

- **Scratch pair** (scratchpad/pch5/e1): a header with `T1::get1`, a creator that's `/FI` of it and `#pragma hdrstop`
  (as event.cpp is), a unit of one caller and one-line functions, under `/O2` and `/Od`. IL files are kept with
  il-dump.py's copy of cl (`xil.py`), and C2's file calls are read from a wine relay trace (`relay.py`).
- **The `.pch` is the creator's `ex` file.** C2 maps the unit's `gl`, the `.pch`, `ex` and `sy`. The function records in
  the `.pch` sit at the offsets that a plain compile of the same header gives them in its own `ex`: all 417 records of the
  game's header (`pchmap.py`). A compile that isn't `/Yu` starts its `ex` with a reserve record (`5b 80 38 04` and zeros
  to 0x438), which becomes the `.pch`'s header. A `/Yu` unit's `ex` has no reserve and starts at 0.
- **The rule.** The caller is held when the precompiled inline's record starts past the caller's own record in the unit's
  `ex`. With get1 at 0x43f, a caller at 0x438 is held and one at 0x492 isn't. Under `/O2` a held caller goes to the end
  of the unit, not to where the inline becomes ready. That point is only what `/Od` shows, as the inline's own copy, and
  pch3's "after 13 functions" was that (docs/symptoms/2026-11-23-0222-*). The order is the same whatever the names'
  lengths or the `.pch` header's paths.
- **On the game** (`gather.py`, `waits.py`, `model.py`): each own function's `ex` offset and the `.pch` offsets of the
  precompiled inlines it reaches (directly and through their own inlines in the `.pch`). The ones it marks are exactly
  the end-of-unit tail of Matrix.cpp, AnimBlendSequence.cpp, AnimBlendHierarchy.cpp, AETwinLoopSoundManager.cpp,
  Quaternion.cpp and credits.cpp. In AnimBlendNode.cpp it marks NextKeyFrameNoCalc, GetCurrentTranslation,
  GetEndTranslation and the two Compressed ones, held on CAnimBlendSequence::GetNumKeyFrames (0x7d35) and GetKeyFrame
  (0x7da2). That is the original's order, from Android's definition order. The unit's tail is the pch-held functions in
  definition order, then the ones held for the unit's own later functions (seen with plain functions added at the end:
  they come out in the middle of the inline copies, ahead of the held ones). Over the game, 141 functions are marked and
  come out late, and 61 are marked and look in place, AnimBlendNode.cpp's 5 among them because nothing in place comes
  after them. A whole-unit order model would need reorder.py's internal-hold model as well. That isn't done.
- **The `/Yc` side, scratch pair:** none of these changes the `.pch`'s offsets or the order:
  - in the creator, ahead of `#pragma hdrstop`: a call to the inline, its address (event.obj then has its copy), ten
    classes with inline members, thirty functions;
  - around the header: `#pragma auto_inline(off)`, `inline_depth(0)`, `inline_recursion(on)`, `optimize("", off)`,
    `intrinsic`, `function`;
  - the creator alone with `/Ob0`, `/Ob1`, `/Od`, `/Os` or `/Gy-` (a measurement, not a setting the build could have);
  - `/Yc` through the name or through `#pragma hdrstop`, the unit with `#pragma hdrstop` itself, `/Yd`, `/Zi`, `/Z7`.
  - `/YX`: its second run makes the header again, with the reserve, and its caller at 0x438 is held on get1 at 0x43f.
  - `/Gm /Zi` hangs under wine (mspdbsrv), and those processes of mine were stopped.

  Text above event.cpp's `#pragma hdrstop` comes after the forced include, so it follows every header inline. The reserve
  is the `.pch`'s header and is fixed. Only the list's content and order place the header's inlines.
- **pchm's 17, deficit by deficit:** how much more IL of its own each held function would need ahead of it (the inline's
  `.pch` offset less its own):

  | unit | held | deficit (bytes) | reached inline |
  |-|-|-|-|
  | credits.cpp | 1 | 916 | CTimer::GetTimeInMilliseconds (0x454) |
  | Matrix.cpp | 9 | 192 to 4833 | CMaths::Cos (0x2935), CMatrix::CMatrix() (0x4809) |
  | handy.cpp | 1 | 2170 | CVector::operator+= |
  | VehicleAnimGroupData.cpp | 3 | 2387 to 23461 | CVector, CMaths::Pow, CAnimBlendHierarchy::GetAnimSequence |
  | Quaternion.cpp | 7 | 4600 to 26740 | CMaths::Cos, Sqrt, ACos, ATan2, CQuaternion::Copy, InitSlerp |
  | AnimBlendSequence.cpp | 7 | 26040 to 31303 | CAnimBlendSequence::SetFlag, IsFlagSet, GetKeyFrame, (De)CompressQuaternion |
  | AnimBlendHierarchy.cpp | 5 | 29998 to 31456 | CAnimBlendSequence's and CAnimBlendHierarchy's accessors |
  | AnimBlendAssociation.cpp | 6 | 22096 to 31148 | CAnimBlendHierarchy's accessors |
  | AnimBlendAssocGroup.cpp, RpAnimBlendClump.cpp | 5 | 3543 to 33433 | CAnimManager::GetAnimation, CAnimBlendHierarchy::GetHashKey |
  | AETwinLoopSoundManager.cpp, AEWaterCannonAudioEntity.cpp | 8 | 19010 to 41785 | CAESound's setters, CAEAudioEntity::~CAEAudioEntity |
  | CarFXRenderer.cpp, CustomBuildingPipeline.cpp | 11 | 14966 to 35781 | CCustomCarEnvMapPipeline's and CustomEnvMapPipeMaterialData's accessors |
  | PC_PlantsMgr_overlay.cpp, font.cpp, TxdLoad.cpp | 10 | 13264 to 21999 | CRGBA::~CRGBA, CRect |

  Their Android includes are ours, or the extra ones are mobile-only (credits.cpp's MobileMenu.h and TouchInterface.h).
  No order of the list helps either, as most of the deficits are a large part of the header's 58 KB of IL. Even with
  AnimManager.h's closure first, AnimBlendHierarchy.cpp's first functions (0x123 to 0x95b) would still be held.
- **A constraint on the original:** AnimBlendSequence.cpp's SetBoneTag (`ex` 0x233) inlines SetFlag (0x7a8c) and was in
  place there. AnimBlendNode.cpp's NextKeyFrameNoCalc (0x137a) inlines GetNumKeyFrames (0x7d35), 0x2a9 further down the
  same header, and was held. Under this rule, with one header for the game, the original's AnimBlendSequence.cpp had at
  least 3.7 KB more of its own IL ahead of SetBoneTag than its AnimBlendNode.cpp had ahead of NextKeyFrameNoCalc. That
  is one rule and one header. So the 17's difference is in what each of those units compiled, not in how event.cpp
  made the header.

## Decided

- **No arrangement of event.cpp or precompiled.h frees the 17.** The `/Yc` unit can't place the header's inlines. They
  sit where the list's content and order put them, behind a fixed 0x438 reserve that the `/Yu` units' IL doesn't have.
  The 17's deficits are bigger than any order of the list could make up. pch2's COMDAT lead is answered too: event.obj
  emitting a header inline's copy changes nothing in the `.pch`.
- The 40 stay in ord8's census under "built under an empty precompiled header". The open question is now narrower: what
  those units of the original had ahead of their held functions (between 0.2 and 42 KB of IL in each), or a C2 that
  didn't compare these two offsets. sp1 found SP1's compiler gives identical objects.

## Next

- A per-unit lead for the 99: `deficit = .pch offset - ex offset` says how much IL a held function lacks, so includes
  can be scored without a compile. Matrix.cpp's RotateZ (192), operator* (339) and credits.cpp (916) are the smallest.
- A whole-game order model would join `waits.py`'s pch holds to reorder.py's model of holds on the unit's own functions.
- Scratch (backed up to ~/.cache/gtasa-maintainer/pch5/): `e1/` (the pair, m1-m7.sh), `xil.py`, `relay.py`,
  `c2dis.py`, `ilrec.py` (records of an `ex` or `.pch`), `pchmap.py`, `waits.py`, `gather.py`, `model.py`, `gt.py`,
  `gf.py`, `bis.py`, `g-main.json` (the whole game's offsets), `waits17.txt`.
