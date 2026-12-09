# 2026-11-23: cpy3, GetCurrentTime's and KeepIt's copies under LINK 7.0 (#3901, #2970)

**Job:** the inline copies left after cpy2 (journal 2026-11-23-2330-cpy2-*) that move LINK 7.0's .text under
`link7.py --emulate-order`. First 474540, `CAnimBlendAssociation::GetCurrentTime`, which cpy2 and unc left as "the
include question".

## Notes as I go

- *GetCurrentTime (474540).* 22 objects emit `?GetCurrentTime@CAnimBlendAssociation@@QAEMXZ`. Only replay.cpp's copy
  is named `GetTickCount`, because replay.cpp includes controllerconfig.h, and so windows.h, ahead of
  AnimBlendAssociation.h. The original has one copy, at replay.cpp's 45b0a0. The question is only whether all the
  units named it alike, not which name they used. unc assumed GetTickCount, which would need windows.h ahead of the
  header in 21 more units. AnimBlendAssociation.cpp, AnimManager.cpp and AnimBlendUpdate.cpp read that header straight
  after the precompiled one, and windows.h in the precompiled header is ruled out (realpch, 2026-11-20: MemoryMgr.h's
  MoveMemory). So the other way round: replay.cpp named it GetCurrentTime too. replay.obj is the first of the 23 objects
  in link order, so LINK keeps its copy at 45b0a0 and folds the rest into it. AnimBlendAssociation.h now `#undef`s the
  macro, as AnimBlendSequence.h does for MoveMemory and FileMgr.h for GetCurrentDirectory. The change adds no symbols,
  so no counts move. config/matched's 45b0a0 row takes the new name.
- *ScaleAllForced (460630, #2781).* I wrote the two calls out the way an inlined call is scoped: a block with the
  parameters as locals (`CMatrix &Matrix = ...; float s = ...;`), and the loop as `for`, `while` or `do`, with the
  probe at 34. Each comes out 2174 to 2185 bytes off from +29, which is worse than lnk6's written-out forms. Left.
- *KeepIt (57c330, #2970).* PrintMap's one probe needs an inline call in the section block, and cpy2 found no form
  without one. The call doesn't have to be KeepIt. It can be any header inline whose copy the original already has
  from an earlier object. `CModelInfo::GetModelInfo(i);` (copy at 403da0) matches with KeepIt's definition removed.
  `CStreaming::GetModelFlags(i)` (2200 bytes off), `CPad::GetPad(i)` (an out-of-line function, 2299) and no probe at
  all (2143) don't match. The probe stays a FAKEMATCH under #2970, but the invented identity function is gone, and
  LINK has no copy left to keep.
- *SetCamDirectlyBehind (52cd90).* Process_FollowPed_SA's two calls match when both are written out as the inline's
  own expansion with a `this`: `CCamera *pCam = &TheCamera;` in a block, then the store, the `if` on the flag (or on
  a `bool` parameter local) and the store under it. A `CCamera &` local works too. Without the pointer it's 19 bytes
  off at +754 (the bool alone, reading the flag back, the stores through TheCamera). The pointer and the stores but no
  `if` is 15 bytes off. So what the count needs is the inline's `this` and its test. Nothing backs a local pointer to
  TheCamera in libGTASA's DWARF or in Android's text, and this unit has no FAKEMATCH tag now, so that form isn't
  landed.
- *The others.* H (#2834): no header inline takes a float by value and halves it. DotProductUnbracketed (#1985):
  Vector.h's friend DotProduct is the only CVector dot product in the headers. rwD3D9RasterGetTopRaster (#2892):
  RenderWare's headers have only RwRasterGetParent. GetAnimLoopStart/End: none of PlayerPed's DWARF locals with no
  location fits a dead call. Nothing new for any of them.

## Done

- AnimBlendAssociation.h `#undef`s windows.h's GetCurrentTime. replay.cpp's copy keeps its name and is LINK's one
  copy. Same bytes.
- Frontend.cpp: PrintMap's probe calls `CModelInfo::GetModelInfo(i)`, and the file's KeepIt is gone. Same bytes.

## Measured

`link7.py --emulate-order --compare`, origin/main 7835ed82c / this branch:

| | main | branch |
|-|-|-|
| .text in place | 0x61fdd (9.18%), first drift 460630 | 0x628f8 (9.24%), first drift 460630 |
| drift rows (lnk6's drifts.py) | 16 | 14 |
| COMDATs from another object | 2 | 2 |

Gone: 474540 (GetCurrentTime) and 57c330 (KeepIt).

## Left

- 460630 ScaleAllForced (#2781), 4cd360 rwD3D9RasterGetTopRaster (#2892), 52cd90 SetCamDirectlyBehind (its matching
  form above needs a local nothing backs), 608f00/61c0f0 GetAnimLoopStart/End, 6b5750 DotProductUnbracketed (#1985)
  and 70cdd0 H (#2834). The 46a610 pair, 7bb77c and the LIBCMT rows aren't copies.

## Learned

- When a header inline's copies come out under two names (here a windows.h macro renamed one unit's), the original's
  single copy says only that every unit used the same name. Pick the name that changes the fewest units: one
  `#undef` instead of windows.h in 21 units.
- A FAKEMATCH probe that has to be an inline call can call a real header inline whose copy the original already has
  from an earlier object. LINK then folds it, and the probe's invented function goes away.
