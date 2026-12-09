# 2026-11-16: fm6, the FAKEMATCH sites no pass had reached, with every method at once

**Done:** listed main's 297 `FAKEMATCH (#` sites, each with its function, and crossed them with the fm1-fm5 journals:
about 130 sites in 70 functions were in none of them. Of those, about 50 have nothing to read: PC-only code (replay.cpp's
packets, the D3D9 driver and d3d9raster.c, osw.cpp, StencilShadows' edge objects, sub_5d8590, RwCam, DrawPlayerInfo)
or zyqvolt's audio, or #2518's pads. On the others I ran line-diff, then read the DWARF's locals, the rows' columns and
the inlined-call lines together. A new scan listed, for every tagged function, the DWARF's own locals whose names our
text lacks. That scan led to most of the changes below. Every change is byte-exact in try-func and the full build.

**Tags removed (2):**

- `CRadar::DrawEntityBlip` (587000, #2331): the bracket in `float dir = (airstrip_table[...].direction);` is the
  original's. solo13 had left it open: the columns fit the bare form at depth 10 with `if(` as well. The depth comes
  from the neighbouring line. 1325's DrawRotatingRadarSprite call is at column 10, which is depth 9. 1324's test at 14
  then fits `if (`. 1323's index at 38 and member at 57 are one column past what r15c gives the bare form at that
  depth (37 and 56). A space there would compile as the bare form, and that form copies through edx. #2331 can close.
- `CPopulation::AddToPopulation` (614720, #2529, one of its two sites): libGTASA puts the PlayerInFocus load on
  pPlayer's line (1227:42). With Android's `Int32 PlayerForGeneration = CWorld::PlayerInFocus;` and `[PlayerForGeneration]`,
  r15c puts it on the declaration (line-diff's `=split`). Our `[CWorld::PlayerInFocus]` with PlayerForGeneration
  declared bare (no location in the DWARF) gives the original's rows exactly, and matches.

**Forms changed, tags kept or narrowed (DWARF-backed, bytes unchanged):**

- `CRadar::ClipRadarPoly` (585040, #2503): x and y are gone. In their place is the DWARF's one `CVector2D temp` for
  the block (3445), with `temp = pClipVerts[num];` and `pClipVerts[num] = temp;`, which are the operator= inlines at
  3465 and 3470. The search loop's per-iteration temp is merged into it. `before = (i+3)&3` is libGTASA's text (rows
  3432:15/18), and cl folds it the same. The tag now covers only `clip`: the DWARF has no such local. Android's
  `prevClip = ...` form is 0x37c bytes, and its ternary is 0x37a. Android's `num++` before prevClip and its
  `pClipVerts[i] ...; num = 4` both fail.
- `LineRadarBoxCollision` (584e00, #2503): adds the DWARF's unused vecFinalPosition and vecFinalNormal. Per-block y and
  x fail with every combination of those and the result forms. `result = CVector2D(...)` third in each block fails
  too, though the inlined operator= lines (3338 and so on) put it there.
- `CCollision::ProcessColModels` (4185c0, #2443, #2344): adds the DWARF's disk-block nNoOfSphereIndicesA (6387),
  fSuspensionDistSqr (6398) and pPlanesA (6666, no location). All 31 combinations of `i` for `k` and the two bracket
  removals still fail with them. Android's pPlanesA use is off.
- `CPathFind::GeneratePedCreationCoors` (44e790, #1766): adds Android's OuterRingDistSqr (the DWARF's, no location).
  The bracket is still needed.
- `CEventHandler::ComputePedCollisionWithPlayerResponse` (4be7d0, #1233): adds the DWARF's pGroup (2042). Android's
  `[GetGroupID()]` and `< 3` are both other code here.
- `CClothesBuilder::ConstructTextures` (5a6040, #795): txd1c and txd28 are now the DWARF's legsTxdIndex and
  faceTxdIndex. The feet get their own feetTxdIndex, which gives the same frame. That leaves three slot variables
  under the tag. Mobile's faceKey form fails.
- `CTaskComplexLeaveCar::CreateNextSubTask` (6419f0, #983): adds Android's `CPed *pPassenger = NULL;`. The DWARF's has
  no location, so the tests read the seats. Android's unconditional door still fails.
- `CTaskComplexUsePairedAttractor::CreateSubTask` (638d30, #1751): adds the DWARF's two
  pPartnerTaskWaitForAttractorPartner locals. The NULL store is still needed.
- `CMenuManager::ProcessFileActions` (578d60, #2113): adds the DWARF's action_done and DeleteSuccessFull, and puts
  SaveSucessFull ahead of found_pack (2505 and 2507). The store is still needed in all 15 combinations.

**Tried, nothing to change:**

- #628 (SetClump): 279's columns are evenly spaced with no `)`. Android's `if (RpSkinGetVertexBoneWeights)` (274) isn't
  in PC's asm.
- #2504: libGTASA's 3117 is 22 characters longer before its `-` than `ty = 11 - y;`. PC folds the 3000 into x - 6 and
  5 - y.
- #2749: the Floor line has no rows.
- #1118: cases 88-91 have no rows (merged).
- #2055: the columns rule the mass bracket out (`* fStrikeDamage` at 62).
- #2552: the DWARF's dry-branch rgbaSplashWaterColor and rgbaSplashWaterColor2 (4811-4812) break the function, with or
  without vecSplash's block.
- #2674: every DWARF local is in our text.
- #2345: padcheck had already tried fMoveSpeedMag.
- #2514 (Ped.cpp), #2181, #2182, #1751 (EventSources), #2264, #1691, #2787 and #2151: their hunks are layout, or
  mobile's text differs.

**Learned:**

- A column that fits two depths is settled by a neighbouring line of fixed shape, such as a call's name. That was
  enough to take a bracket's tag off.
- A global read on a use line, where the text puts it in a local's initialiser, means the original reads it there.
  r15c keeps the first load's line when it merges two.
- The DWARF's locals that our text lacks can be scanned for (in fm6's scratch folder: missing_locals.py). Here they
  were nearly always neutral: they didn't replace any tag's count.
