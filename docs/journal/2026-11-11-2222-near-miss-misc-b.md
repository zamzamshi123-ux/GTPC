# 2026-11-11: Near-miss drafts, Renderer/Core/FrontEnd/misc (second half, 0.80–0.90)

## Done

- Matched `CSprite2d::DrawBarChart` (728640, #312), `CMenuSystem::InputStandardMenu` (580800, #183) and
  `CPostEffects::SetupBackBufferVertex` (7043d0, #40).
- `CWorld::TestSphereAgainstSectorList` (566140, #174) is back to differing only in its frame layout (29 to 9
  instructions): the bound sphere's centre is set from a `CVector` temporary.
- Noted what else was tried on CreateInstance (4c9680), GetSkillStatIndex (743cd0), IsEnvirinmentMappingSupprted (5d8980),
  HandlePadButtonUp (744930), ProcessFileActions (578d60), ProcessCurrentString (71a220), ClearThisPrint (69ea30) and
  Set4Vertices2D (70e1c0). PreRender (535fa0) and the two d3d9raster.c drafts (4cc5c0, 4ca290) weren't worked on.

## Learned

- Three structural forms, none found by parentheses searches (see the 2221 symptoms): values written out at each use
  instead of kept in locals (DrawBarChart), `x--; while (c) x--;` instead of a do-while (InputStandardMenu), and dividing by
  the `int` instead of its float local (SetupBackBufferVertex).
- pg.py's byte score can drop by half when a variant only makes the function the original's size (DrawBarChart: 790 to
  403 bytes while the normalised count went from 79 to 164 instructions). Score by nd.py.
- #1832 (RenderWare built with VC6) needs `deps/vc6`, which isn't on this machine yet: `build.py` stops at
  `src/RenderWare/driver/common/cpuext.c`. This branch merges main only up to 52c2cfbca.

## Next

- The remaining drafts' comments say what was tried; register-allocation ones (ProcessFileActions, ClearThisPrint,
  ProcessCurrentString, HandlePadButtonUp/Down) didn't react to locals or Android's text.
