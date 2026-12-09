# 2026-11-25: #3750 (pch6) Matrix.cpp in Android's order, and what pchm's units are short of

**Asked:** for each function of pchm's 17 units that waits on a precompiled inline, how much IL of its own the unit
lacks ahead of it (pch5's rule, docs/symptoms/2026-11-25-1428-*), and what backed source could supply it: headers the
original unit read that ours doesn't, header inline bodies the unit parses, definitions that belong earlier (Android's
order). No pads and no invented code. Apply what's backed, smallest deficits first.

**Answer:** Android's order in Matrix.cpp frees two of its waiters and puts operator= back in the original's run: 148
to 145 (146 to 143 on 7640d1c20, after #4135). Nothing backed comes close for the rest.

**Baseline:** 8ea9f7ed1, `matches`. `link7.py --compare`: 148 of 11735 functions out of place in 72 objects (not 161:
main moved since the brief). credits.cpp is already 0 (#4131), so pchm's units are 16 with 39.

## Done

- **Matrix.cpp, 12 to 9.** Ours had `CMatrix::operator=` and `SetRotate(const CQuaternion &)` at the end of the file
  (ord2's emission order, #3766). Android defines them after UpdateRwMatrix and after `SetRotate(float, float, float)`.
  Both still wait, as the original has them: operator= on UpdateRW, SetRotate on GetUp (`.pch` 0x4b6b). They now come
  out in the original's tail order (Update, UpdateRW, operator=, ...), and their IL (0xb8 and 0x3c2 bytes) is now
  ahead of the Rotate functions. RotateY (ex 0x24d3 to 0x294f) and RotateZ (0x2875 to 0x2cf1) pass CMaths::Cos at
  0x2935 and are in place. RotateX moves from 0x2135 to 0x25b1, still 0x384 short. Same bytes. `.bss` and `.data`
  have nothing in this object, `.rdata` objects in order stay 303 of 333. reorder.py's own Android candidate moves six
  groups and gives 13, so it never offered this one.
- Tried, not kept (try-func, then the object's count): Quaternion.cpp with the three Set functions first (Android's
  order), 1 to 3; AETwinLoopSoundManager.cpp in Android's order, 2 to 3.
- **No list order:** matrix.h first in precompiled.h (ahead of Timer.h, Clock.h, FileMgr.h and Draw.h, so CMaths::Cos
  comes 0xdf4 earlier) takes Matrix.cpp from 9 to 7, but the whole game goes from 145 to 196. Not kept.
- **Headers the original read:** each unit's include closure (cl `/Zs /showIncludes`, with and without the precompiled
  header) against the files of its compile unit in libGTASA's line table. The only game headers the CUs read that ours
  don't are AnimManagerData.h (AnimBlendAssocGroup.cpp, VehicleAnimGroupData.cpp), a struct with no inline bodies, and
  for PC_PlantsMgr_overlay.cpp nothing (Android has that file too, with its own four includes). The rest are RenderWare's
  internal ba*.h, which PC's game code doesn't read. The units' own headers have Android's inline bodies, except
  TimeCycle.h's GetRedGrade, GetGreenGrade and GetBlueGrade (handy.cpp), which are mobile-only and about 0.3 KB anyway.
- **Definition order:** ours against Android's, function by function, for all 16. Only Matrix.cpp, Quaternion.cpp,
  AETwinLoopSoundManager.cpp, AnimBlendHierarchy.cpp, handy.cpp and font.cpp differ. The four not tried move
  functions that come after the waiters, or too little IL: AnimBlendHierarchy.cpp's destructor and Shutdown are
  under 0x100 bytes against 30 KB.

## What's left: deficits on the new tree

Bytes of the unit's own IL each waiter lacks (`.pch` offset of the farthest precompiled inline it reaches, less its own
`ex` offset; scratch `waits.py`). A few of these also wait in the original (Matrix.cpp's SetRotate(CQuaternion) and
Invert, at the end of its run there too).

| unit | held | deficit (bytes) | reached inline |
|-|-|-|-|
| Matrix.cpp | 7 | 900 (RotateX) to 4647 (SetRotateXOnly) | CMaths::Cos 0x2935 |
| handy.cpp | 1 | 2170 | CVector::operator+= |
| VehicleAnimGroupData.cpp | 3 | 2387 (GetGroup) to 23461 | CMaths::Pow, CVector, GetAnimSequence |
| AnimBlendAssocGroup.cpp | 4 | 3543 to 33433 | CAnimManager::GetAnimation, GetHashKey |
| Quaternion.cpp | 7 | 4600 to 26740 | Cos, Sqrt, ACos, ATan2, Copy, InitSlerp |
| font.cpp | 6 | 13264 to 19862 | CRGBA::~CRGBA, CRect |
| CarFXRenderer.cpp | 2 | 14966 to 15160 | CCustomCarEnvMapPipeline's light mult |
| PC_PlantsMgr_overlay.cpp | 3 | 15468 to 19593 | CRGBA::~CRGBA |
| AEWaterCannonAudioEntity.cpp | 1 | 19010 | CAESound::SetEnvironment |
| TxdLoad.cpp | 1 | 21999 | CRect::CRect |
| AnimBlendAssociation.cpp | 6 | 22096 to 31148 | CAnimBlendHierarchy's accessors |
| AnimBlendSequence.cpp | 7 | 26040 to 31303 | its own header's accessors |
| CustomBuildingPipeline.cpp | 9 | 29920 to 35781 | CustomEnvMapPipeMaterialData's accessors |
| AnimBlendHierarchy.cpp | 5 | 29998 to 31456 | CAnimBlendSequence's accessors |
| RpAnimBlendClump.cpp | 1 | 32138 | GetHashKey |
| AETwinLoopSoundManager.cpp | 7 | 36030 to 41785 | CAESound's setters |

Some can't be in place under any `.pch` that holds their inline: a precompiled record never starts below 0x438 (the
reserve), and AnimBlendHierarchy.cpp's FindSequence is at 0x123 while the original has it right after the
constructor. So there the inline wasn't in that unit's precompiled header, or the unit had other IL ahead that nothing
in Android or libGTASA shows.

## Decided

- Matrix.cpp keeps Android's places for operator= and SetRotate(const CQuaternion &): 148 to 145, same bytes. Rebased
  on 7640d1c20: 143 of 11735 in 72 objects, COMDATs from the wrong run 0 of 16173, `.bss` 241 of 241, `.rdata` 303 of 333.
- Nothing backed fills the others. The smallest gaps after this (Matrix.cpp's RotateX 900, handy.cpp 2170,
  VehicleAnimGroupData.cpp's GetGroup 2387) have Android's includes, Android's definition order ahead of them and
  Android's header bodies. The 36 left stay in ord8's census under the empty precompiled header.

## Next

- Scratch (backed up to ~/.cache/gtasa-maintainer/pch6/): `percount.py` (per-object count from the build's objects),
  `trial.py` (try-func `--keep` and that object's count), `deforder.py` (definition order against Android's),
  `cufiles.py` with `dl.txt` (libGTASA's CU file lists), `incl.py`/`incl_all.py`/`cucmp.py` (include closures against
  them), `waits-now.txt` and `deficits.txt`.
