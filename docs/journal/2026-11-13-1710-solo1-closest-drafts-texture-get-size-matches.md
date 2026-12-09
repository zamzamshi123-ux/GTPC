# solo1: the closest drafts, game and RenderWare together; `_rwD3D9NativeTextureGetSize` matches

## Done

All 188 `nonmatching` rows (133 game, 55 RenderWare) ranked by differing instructions, with the masked sequence diff
(ch27's `sd.py`, `MASK=1 SCALED=1`, cut at the last `ret` on each side). The closest thirty, as instructions differing,
hunks, bytes:

| instr | hunks | bytes | address | function |
|---|---|---|---|---|
| 0 | 0 | 2 | 5ea220 | `CPedAttractorManager::IsApproachable` (frame offsets only) |
| 0 | 0 | 75 | 6a8c00 | `CAutomobile::ProcessBuoyancy` (rewritten; zsrv's file) |
| 1 | 1 | 1 | 7f7730 | `_rwD3D9CameraClear` |
| 1 | 2 | 4 | 749f70 | `RpClumpClone` |
| 1 | 2 | 6 | 501960 | `CAEVehicleAudioEntity::ProcessDummyJet` (audio, skipped) |
| 1 | 2 | 25 | 6cf1a0 | `CTrailer::SetupSuspensionLines` |
| 2 | 1 | 2 | 80b5d0 | `assignindex` |
| 2 | 1 | 393 | 627600 | `CTaskSimpleGangDriveBy::LookForTarget` |
| 2 | 3 | 5 | 45d060 | `sub_45d060` (replay) |
| 2 | 3 | 31 | 62e540 | `CTaskSimpleStealthKill::ProcessPed` |
| 2 | 3 | 58 | 557530 | `CRope::Update` |
| 2 | 4 | 20 | 73af00 | `FireOneInstantHitRound` (held by zsrv) |
| 3 | 5 | 23 | 7ef1f0 | `CameraBuildParallelViewMatrix` |
| 4 | 2 | 129 | 5ef710 | `CPedAttractorManager::RestoreStuffFromMem` |
| 4 | 5 | 13 | 7f8640 | `RwD3D9ChangeVideoMode` |
| 5 | 4..5 | | 486720, 470750, 5618d0, 51b850 | script5/11 readers, `CTimer::UpdateVariables`, `Process_DW_BirdyCam` |
| 6 | 4..12 | | 512b10, 612f90, 816a80, 5d8cd0, 7ed670 | `Process_AttachedCam`, `ChooseCivilianOccupation` (zsrv), dual matfx render, `pluginEnvMatStreamWriteCB`, `VectorMultPoints` |

Everything in the top fifty has notes from three to fourteen passes, so I read each one's diff against its notes and
only compiled where something new was in sight.

- **`_rwD3D9NativeTextureGetSize` (4cd360, #93) matches.** 46 instructions off (357 bytes) at the start. Two things were
  wrong in the text: both LockRects passed `D3DLOCK_NOSYSLOCK` too (the binary pushes 0x8010), and the format wasn't
  read into a local (the original's `xor ecx, ecx; mov ch, [eax + 23h]`). The aligned `ebp` frame came from one
  statement: removing only the cube loop's uncompressed `lockedRect.Pitch` read gave the plain frame, while removing
  any of the other three kept it. `_rwD3D9NativeTextureWrite`, next to it, works out each level's size into a
  `levelSize` local in an if/else and adds it after; written that way in both of GetSize's loops it matches. No
  FAKEMATCH: the local, the format local and the flags are each what the asm shows (the format local and the flags
  each cost bytes when taken out again). Symptom 2026-11-13-1706.
- **`assignindex` (80b5d0)** unchanged, a note added. VC6's commute log decides the two `lea`s: `add tv339 width` puts
  the corner's C2 temporary ahead of `width`, and no temporary can hash below a low variable number. Summing `col1` from
  `col0` makes the corners the box's split members, numbered below `width`, and all four sums come out as the
  original's, but the corners then lose `originArg`'s dead slot and the frame is 0x20 against 0x24 (29 bytes, three
  instructions). So the original had the corners as low-numbered variables and still the base text's frame.
- **`_rwD3D9CameraClear`, `IsApproachable`, `RwD3D9ChangeVideoMode`, `CameraBuildPerspClipPlanes`,
  `_rpWorldPipelineOpen`, `rwD3D9RasterCopyQuad`, `pluginEnvMatCopyConstructorCB`, `CPickups::RenderPickUpText`,
  `CWorld::TestForBuildingsOnTopOfEachOther`, `sub_5d8590`, `FrameSyncHierarchyRecurseNoLTM`, `HeapFreeBlocksNewEntry`**:
  read against their notes, no new lead, not compiled.

Two scans in scratch helped pick: one for drafts whose prologue differs from the original's (frame size, saved
registers, `and esp, -8`), which found 4cd360's aligned frame, and one for instructions that differ only in a
constant or offset, mostly relocations but also 4cd360's lock flags.

## Learned

- When one statement decides a whole-function property like the frame's alignment, take out each reference on its own
  and see which one does it. Then look for the same computation elsewhere in the file and copy its shape (symptom
  2026-11-13-1706).
- For VC6 integer sums, the commute log says why a `lea`'s base is the other way round. A C2 temporary always sorts
  ahead of a named local, so the original's operand was a variable, not a temporary.

## Next

- `assignindex`: a form where the corners are variables (box members or named locals) and the frame stays 0x24, so
  originArg's slot still takes a corner.
- The dead-store drafts (`RenderPickUpText`'s WeaponType, `TestForBuildingsOnTopOfEachOther`'s positions) look like
  one mechanism and might give way together.
