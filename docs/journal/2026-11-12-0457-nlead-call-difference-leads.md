# nlead: working through #1919's call-difference leads

**Done**
- `CTaskSimpleUseGun::SetMoveAnim` (61e3f0) matches: the blend amount's clamp is `MAX(0.0f, ...)`. `CMaths::Max` stayed a
  call (the extra call in #1919's table), and across it cl spilled fMoveLength, which the original keeps on the FP stack.
- `CMenuSystem::DisplayStandardMenu` (580e00) matches: PC calls `CMessages::InsertPlayerControlKeysInString` on the item
  text (the call the original had and the draft didn't), shrinks the text by 0.05 a step, and reads HudColour with PC's
  indexes (DARKBLUE_FRONTEND 12 and GREY 8, not Android's 13 and 9). Brackets round `16 * scale` and the SetScale height,
  and the first product as one term, gave the original's x87 order.
- `CAERadioTrackManager::ChooseDJBanterIndex` (4ea2d0) matches: one shared call per banter group
  ([symptom](../decompiling.md#conditions-switches-and-branch-layout-flow)).
- `SkinGeometryRead`, `SkinAtomicRead`, `SkinCreateSkinData`, `SkinFindNumUsedBones` (rpskin.c): matched here with
  SkinCreate a plain static and the old layout's arm first, but #1922 landed the same change first; main's side kept.

**Closer / notes (still drafts)**
- `CPhysical::ApplySoftCollision` (54a2c0): vecForceB.z zeroed before the 0.01 test (103 to 99 instructions). The
  missing report tail merge happens only when the `if` before the reports doesn't end in an `ApplyMoveForce` call.
- `CTaskComplexKillPedOnFoot::CreateNextSubTask` (62b150): a `return` in the DESTROY_CAR/NONE/STAND_STILL case
  unmerges the TASK_FINISHED calls (676 to 54 bytes) but drops a dead `mov edi, eax`; a full sweep of `return` against
  `p = ...; break;` per case leaves the temporaries rotated one register throughout.
- `CPedPath::CalcPedRoute` (453690): the logging compiler gives PossiblyAddThisNode weighted 55-56 against 74; loop
  shapes and Android's inline order don't change it.
- `TextureDefaultRead` (7f40f0), `_rwD3D9RasterSetFromImage` (8001e0), `RxLockedPipeAddFragment` (806be0),
  `RtBMPImageRead` (7cdf60), the script9 `CTaskComplexSeekEntity` copies: tried, unchanged.

**Left**
- Most of #1919's game leads are in the bracket sweep's list (`nearmiss/allsites.txt`) and weren't touched:
  `DrawBackground`, `ProcessMissionAudioEvent`, `SplitWaterTriangleAlongYLine`, `PlaceMarker`, `MainWndProc` and the
  script switches are tail merges of the ChooseDJBanterIndex kind and worth the same try.
