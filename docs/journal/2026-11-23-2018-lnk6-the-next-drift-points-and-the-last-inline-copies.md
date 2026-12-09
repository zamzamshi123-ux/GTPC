# 2026-11-23: lnk6, the next drift points under `--emulate-order` and #3751's last inline copies (#3736, #3751)

**Job:** the .text drift points of a LINK 7.0 link under `link7.py --emulate-order` from 460630 (replay.cpp's
`ScaleAllForced`, FAKEMATCH #2781) on, and the 3 COMDATs `--compare` says LINK takes from another object
(GetShopLoaded at 463710, GetAnimLoopStart/End at 608f00).

## Notes as I go

- *GetShopLoaded (463710).* Nothing calls 463710, and the only code of the original that reads `ms_shopLoaded`
  (a9a7d8) outside shopping.cpp is script10.cpp's ProcessCommands1900To1999 (46c36b). So script.cpp's copy came from a
  call whose result folds away. CMissionCleanup::Process has libGTASA's DWARF local `pShopName` (line 1240, no
  location, no inlined call, no row on its line): declared and initialised from `CShopping::GetShopLoaded()`, an
  inline returning an array's address, it's dead and leaves no code but a copy. Written so (with `#include
  "shopping.h"` for VC10, which has no precompiled header), script.cpp is the same bytes (try-func 0 failed).
- *GetAnimLoopStart/End (608f00).* The original's PlayerPed.cpp has only two reads of a CWeaponInfo's +0x40/+0x44
  floats outside the copies: ProcessControl's minigun compares (60ec2d `fcomp [ebp+44h]`, 60eca6 `fcomp [ebp+40h]`),
  so those are the calls. libGTASA's ProcessControl has no inlined GetAnimLoop* (mobile read the members). As calls,
  the 2D speed magnitude at +a3f pops y (10 bytes), as cpy found.
- *GetAnimLoopStart/End, the budget.* With both calls in, each of ProcessControl's inline accessor calls ahead of the
  2D magnitude (lines from the top to `vec2DMoveSpeed`: GetPlayerData, GetPedIntelligence, GetWeapon, GetWeaponType,
  GetWeaponLockOnTarget, GetPedType, GetMoveState, CTimer's GetTimeStep, GetTimeInMilliseconds and
  GetTimeElapsedInMilliseconds) written as its member read, one at a time (scratch sweep, 78 sites): none gives the
  budget back. Most stay at the magnitude's 10 bytes, the rest differ more. Left as it was.
- *All the drift points at once.* section_drift stops at the first input out of place. A scratch script reading
  LINK's map against the reference link's lists every place where LINK's .text address minus the original's
  changes. On main (945ca6c57) under `--emulate-order`, each change past 460630 is one of lnk5's and unc's inlines the
  original has no copy of, or one of the 3 COMDATs:

  | original | shift | cause (LINK's extra copy just before) |
  |-|-|-|
  | 460630 | +0x30 | replay.cpp's `ScaleAllForced` (FAKEMATCH #2781) |
  | 463710, 46a290 | -0x10, +0x10 | GetShopLoaded taken from script10.cpp (fixed here) |
  | 474540 | +0x10 | `CAnimBlendAssociation::GetCurrentTime` (the original's is named GetTickCount, an include question) |
  | 4cd360 | +0x10 | d3d9raster.c's `rwD3D9RasterGetTopRaster` (#2892) |
  | 502720 | +0x10 | `CAEDataStream::GetID` (the decoders read `m_ID` in the original) |
  | 52cd90 | +0x20 | Camera.cpp's `SetCamDirectlyBehind` (Process_FollowPed_SA's two calls, a count) |
  | 57c330 | +0x10 | Frontend.cpp's `KeepIt` (#2970) |
  | 608f00, 61c0f0 | | GetAnimLoopStart/End taken from TaskAttack.cpp |
  | 652ed0 | +0x10 | const `CMatrix::GetRight` (TaskCarUtils.cpp) |
  | 6b5750 | +0x20 | `DotProductUnbracketed` (#1985) |
  | 6f00d0 | +0x30 | WaterLevel.cpp's `CosTabelUnbracketed` (#2968) |
  | 70cdd0 | +0x10 | Shadows.cpp's `H` (#2834) |
  | 728a90 | +0x40 | sprite2d.cpp's `SinTabelInTableUnits`, `CosTabelInTableUnits` (#2968) |
  | 7d34f0 | +0x10 | libpng's `png_mmx_support` |

  Nothing else moves .text: the function order inside objects and the other copies are all in place under
  `--emulate-order`.
- *ScaleAllForced (460630).* Its two calls written out in case 5 (the helper being ruled out as a function), by
  scratch sweep, 264 variants: `for`, `while` and `do`; the index a new local or the function's `VehicleRef`; the
  scale a local or `(1.0f - Interpolation)` each time; references to the first and third elements in both loops, one,
  neither, or the one-reference form (`xx[i] *= s; float &Third = xx[i + 2]; ...`); the probe at 0 to 50 terms. The
  best, 1 byte at +89e (case 18's flag test `[eax + edx]` for the original's `[edx + eax]`), is fi's result
  (symptom 2026-11-20-2131): `while` or `do`, a local index, the scale a local, references in at least one loop, the
  probe at 32 to 34 terms. `for` keeps the GetSlot calls (about 680 bytes). The written-out loop with a local scale is
  still the likely shape, as the original stores `1 - Interpolation` at [esp+6c] and reads it again for the
  PlaybackCamTarget products, but the 32 C2 numbers the helper's expansion puts ahead of the second `$T` pool aren't
  found. The helper stays, and so does the drift at 460630.

## Done

- script.cpp's CMissionCleanup::Process initialises `pShopName` from `CShopping::GetShopLoaded()` (above), and
  config/matched and config/labels give 463710 to script.cpp (it was script10.cpp's). Same bytes under GNU ld.

## Measured

`link7.py --emulate-order --compare`, on 945ca6c57's objects / this branch:

| | main | branch |
|-|-|-|
| .text in place | 0x60470 bytes (9.02%), first drift 460630 | 0x60469 (9.02%), first drift 460630 |
| .rdata / .data | 15.35% from 85a32c / 73.12% from 8d21f8 | the same |
| COMDATs from another object | 3 | 2 (GetAnimLoopStart/End) |
| .text drift points (the scratch map) | 24 | 22: 463710 and 46a290 gone |
| functions out of place | 614 (139 objects) | the same |

## Left

- 460630 (ScaleAllForced) and the 13 drift points behind it in the table, each one of #3901's inlines or a FAKEMATCH
  helper that its own issue has open. None of them is a layout question any more: under `--emulate-order` the
  .text image is the original's but for those copies.
- GetAnimLoopStart/End: the calls are the original's (its copies and the minigun's two reads say so), but the 10 bytes
  of x87 budget they cost the 2D magnitude still have to come from a form ahead of it that nothing found yet.

## Learned

- A copy of an inline that returns a constant address, in a unit whose code never reads that address, is a call
  whose result was dead: look for a DWARF local with no location where the inline could have initialised it.
- section_drift gives the first drift only; the address delta between LINK's map and the reference's, symbol by
  symbol, gives all of them at once, and each change of it sits right after the copy that causes it.
