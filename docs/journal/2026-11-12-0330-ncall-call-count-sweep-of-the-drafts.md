# ncall: a call-count sweep of every draft

**Done**
- Compared, for every draft in `config/matched` (453 after merging main), how many times our compiled function calls
  each target (`build/src-nonmatching/<unit>.obj`, relocations resolved through `config/matched`, the aliases and the
  `--nonmatching` map) against the original's (`build/gta_sa_original.exe` disassembled over the draft's range, calls
  and tail jumps to known function starts, imports also when called through a register). 60 drafts differ: 42 targets
  the original calls and ours inlines or doesn't call, 26 the other way, 106 counts. The script is
  `/home/owner/.cache/gtasa-pc/helpers/callcmp.py <worktree> [--addr a,b --seq]`; `--seq` diffs the two call orders.
- `loadGrassModelSet` (5dd220) matches: `setGeometryPreLitLum` takes a `CRGBA` by value, which keeps cl from inlining
  it ([symptom](../symptoms/2026-11-12-0330-a-class-parameter-with-a-destructor-keeps-a-call-out-of-line.md)), and
  the flag mask clears normals and lighting, not `rpGEOMETRYPRELIT` (the draft cleared the flag the next call tests).
- `CTaskComplexProstituteSolicit::ControlSubTask` (6669d0): Android's `CMaths::Max(CMaths::Min(...))` for the force
  gives the original's two out-of-line calls (166 differing instructions to 90, ignoring stack offsets).
- `WinMain` (748710): two `SetWindowLongA` arms sharing one `SetWindowPos`, as the original (211 to 145).

**Learned**
- Most count differences aren't inlining: they're tail merges (the original shares one call between arms, as in
  `DrawBackground`, `ChooseDJBanterIndex`, `ProcessMissionAudioEvent`, `SplitWaterTriangleAlongYLine`,
  `MainWndProc`), so the sequence diff is the useful view.
- cl 13 inlines a callee defined further down the file (it compiles the callee first), so moving a definition below
  its caller doesn't stop an inline (see also #1895).
- cl 13's inline cost rises once a caller has grown a lot
  ([symptom](../decompiling.md#calls-and-inlining-calls)).

**Left (leads)**
- The original calls, ours inlines: `CEntity::PreRender` (535fa0) calls `operator*(const CVector &, float)` (40fec0)
  four times, which Vector.h's `return f * v;` makes cheap (early=11, always inlined); spelling its body out stops
  ColSphere.cpp emitting `operator*(float, const CVector &)` (40fe90), so it needs more than the header.
  `CustomPipeRenderCB` (5d9900): `D3D9RenderNotLit` and `sub_5daac0`. `CalcPedRoute` (453690): `PossiblyAddThisNode`
  (known). `CTaskSimpleUseGun::ProcessPed` (62a380): `CWeaponInfo::GetAnimLoopEnd` (608f20), which needs a WeaponInfo.h
  declaration (moves 4c27d4). `PositionPedOutOfCollision` (5e0820), `CProjectileInfo::Update` (738b20): known weights.
- Ours calls, the original inlines: `AddAcquaintanceEvent` (606ba0, the BadlyLit constructor), `CReplay::
  PlayBackThisFrameInterpolation` (45f380, ScaleAll), script9.cpp's `CTaskComplexSeekEntity` instance (496080,
  496270, 496760: `CreateSubTask` and the constructors it inlines), `CTaskComplexFollowPedFootsteps::ControlSubTask`
  (695090: the loop's `operator-`).
- Held by other agents when checked (leads only): `SetMoveAnim` (61e3f0, ours calls `CMaths::Max` the original
  inlines), `Process_M16_1stPerson`, `ResetAverageWeapon`, `DisplayStandardMenu`, `ApplySoftCollision`,
  `CTaskComplexKillPedOnFoot::CreateNextSubTask`, and 23 RenderWare drafts, among them
  `RpClumpClone`, `RpClumpStreamRead`, `RpTriStripMeshTunnel`, `SkinAtomicRead`, `TextureDefaultRead`,
  `_rwD3D9RWSetRenderState` (the original calls eleven render-state helpers VC6 inlines), `_rwD3D9RasterSetFromImage`,
  `RxHeapRealloc`, `_rxChaseDependencies`, `MatFXMaterialStreamRead`.
