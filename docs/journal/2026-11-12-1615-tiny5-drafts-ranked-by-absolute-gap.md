# 2026-11-12: game drafts ranked by absolute gap; PlayHornOrSiren matches (tiny5)

**Done:** every cl 13 game draft (275, status `nonmatching` under config/matched/Game) was compared with
`try-func.py --flags /DNONMATCHING --diff` and counted with helpers/gpl/nd.py (normalised differing instructions), with
try-func's byte count beside it (stack offsets). The scan takes ~11 minutes; the ranked list is in
`~/.cache/gtasa-pc/nearmiss/abs-gaps.txt`. Of the drafts 1-15 instructions off, most were claimed in the last six hours
or sit in units of open PRs; the free ones were taken here.

- `CAEVehicleAudioEntity::PlayHornOrSiren` (4f99d0) matches: the horn type's range test written as two ifs with a return
  each, in place of one `||` test (symptom 2026-11-12-1615).
- `CPed::ProcessEntityCollision` (5e2530) is closer (110 to 105 bytes, 6 to 3 normalised instructions) with two
  statement swaps gen.py found: `bUseUpperPoints` declared first, and the 2D normal's y scaled before x.
- Unchanged, notes in their comments: `sub_4d8490` (4d8490), `ProcessDummyJet` (501960), `ProcessPlayerJet`
  (501650), `ProcessAIHeli` (4fee20), `CarWindscreenShatters` (71c2b0). All are x87/integer scheduling ties inside one
  block, which statement swaps and moves (gp3b's gen.py), argument forms and Android's text don't reach.
- Left alone: `InitApplication` (7486a0) takes its argument in a register WinMain's draft decides, and d3d9raster.c's
  three `_rwD3D9RasterRender*` stubs (4cae40-4cae80) follow rwD3D9RasterRenderGeneric's convention, which is claimed.

**Learned:** gen.py's `noret` generator is a good probe for flow-layout drafts even when its winner changes the meaning:
the place it pointed at (an early return's `||` test) was where the natural fix was.
