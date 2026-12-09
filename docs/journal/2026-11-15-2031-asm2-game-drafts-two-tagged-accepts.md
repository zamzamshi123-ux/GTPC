# 2026-11-15: asm2, the first half of the game drafts: two tagged accepts

**Done:** ranked the 30 game drafts of scratchpad's list A with `tools/rank-drafts.py` and dropped the four with live
claims (4e2ee0, 45f380, 5dad00, 527fa0, all zsrv's from 20:00). Two now match, each with every invented part tagged:

- `_rxD3D9VideoMemoryRasterListRestore` (4cc970, d3d9raster.c): the palette test reads `RwRasterGetFormat(raster)` into
  a local with an invented `RwBool bDebug = FALSE; if (bDebug) format = 0;` between the shift and the test, so the
  demanded-bits pass (docs/symptoms/2026-11-15-1257-*) never sees the test in the shift's block and keeps the
  original's `xor eax, eax; mov ah, [esi + 23h]; test ah, 60h`. The RwInt16 cast of the mip test is tagged with it
  (#2670).
- `CCarAI::UpdateCarAI` (41da30, carai.cpp, with its funclet 837330): c1num's probe measurement from 2026-11-14 made
  real. An identity inline, `KeepIt`, holds one c1 number per call and adds no code; one round UsesSiren() in
  APPROACHPLAYER_FARAWAY, three round DO_DRIVEBY_FARAWAY's target test and one round ESCORT's distance test give the
  original's GetPosition() pairings in every Sqrt distance (#2674).

Measured and noted in their comments, no form found: GetMovieMedia (a dead second def in the track arm still folds to
`mov ax`), sub_45d060 (`__assume` rewrites the case), ProcessLookAroundCam (the target first in CamPos's sum: 91),
UpdateVirtualChannels (a slot reference: 27; integer brackets add no node), readAudioStreams (probes, copies and casts
round the join block's values give the same IL), UpdateCarOnRails (the float SetMoveSpeed overload: no change),
GenerateRoadBlocks (the outer test as gotos: no change), SetupVehicleUpgradeFlags (dead stores into the first prefixes:
still folded), PreprocessHierarchy (a dead second def at the NULL test: no change), PrintMap (probes in the section
test change the code).

**Learned:** a draft whose comment records a probe that "matches the whole function" is a tagged accept waiting to be
made; read every draft's notes for one before measuring anything new. The bDebug join keeps an unfolded shift for a
test as well as a movzx for an `and`, but it changed nothing where constant propagation (GetMovieMedia's returned
constant, SetupVehicleUpgradeFlags' first NULL tests) or the zero-compare admission (PreprocessHierarchy) decides.

**Next:** the other drafts in the list are register colouring, scratch-register turns, frame packing and symbol numbers
with no recorded exact probe; see each one's comment.
