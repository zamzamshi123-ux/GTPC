# 2026-11-15: sched, game drafts whose gap is a scheduling order within a block

**Done**
- 6e52d0 `CRenPar::InterpolateAll` matches (was 11 bytes off, asm). The simulator (#2528 kit) showed two ways to get the
  original's order. One is `movsx ecx, Par2.m_FlowX` at h+s 2 to 26 lower. The other is `push esi` at 2 to 7 higher, on
  the Z/BigWaves/SmallWaves x87 chain. Two #615 nodes on that chain (BigWaves and SmallWaves bracketed) gave the order in
  a test file. libGTASA's columns for the copies inlined in FixVertexOnToLine (WaterLevel.h 138-142) confirm that form:
  each argument on its own line, each product as `Par.m * factor` (`*` with no spaces, `(1.0f-I)`), and the `(Int8)(`
  lines one column left of the BigWaves/SmallWaves lines. So those two start with a bracket, and Z's line does too at the
  body's two-tab indentation. Checked with r15c on a small file (`lines.py --obj --cols`): every column is the
  original's. WaterLevel.h now has that text. Symptom 2026-11-15-0646.
- 554fe0 `CRenderer::ScanWorld`: every code byte is the original's now (147 -> 0). libGTASA has each frustumTri line's
  load, divide and add at the right-hand side's first column, so those lines were a macro. That's true in ScanWorld
  (1362-1371, 1389-1398) and GetObjectsInFrustum (2641-2646). `WORLD_TO_SECTOR(x) (((x) / 50.0f) + 60.0f)` and
  `WORLD_TO_LOD_SECTOR(x) (((x) / 200.0f) + 15.0f)`, in LOD_SECTOR_TO_WORLD's bracket style, supply the 24 nodes rgn
  measured. It's still a draft because of the gbCameraStill DotProduct's term order (z x y against y z x, which predates
  this change). Swapped arguments, GetMatrix().GetForward() and a swapped subtraction don't turn it. The macros are used
  in all three Renderer.cpp functions, and the other two still match. Symptom 2026-11-15-0647.

**Looked at, not changed**
- 45d060 `sub_45d060`: in region 3, Right.z's load (h38 + 2 succs) has to reach tx's load (h37 + 13 succs; the 12 stores
  through pMatrix may alias TheCamera). replay.cpp has no rows in libGTASA, so no macro or bracket can be read from it.
  ch26's block-end reading stands.
- Diffs of all 73 game drafts (helpers/sched2/an.py): only 70e1c0/70e2d0 are pure permutations. idasched found that
  neither is a tie, and Set4Vertices2D's stores are RW macros. 710d50 (store order in its first block) was claimed
  5.5 hours earlier, and 714650 (missing #615 nodes) 4.3 hours earlier, so both were skipped.

**Next**
- Collision.cpp (3496-3506) and pedpath.cpp (255-258) write `CMaths::Floor(x / 50.0f + 60.0f)`. If libGTASA's rows show
  one column there too, they're the same macro. Those functions match now, so it would be for the text only.
- 714650 `CClouds::RenderSkyPolys` is "6 nodes short" at its first poly's region break. Read its rows for one-column
  right-hand sides, which would be macros.
- Helpers: /home/owner/.cache/gtasa-pc/helpers/sched2/ (`v.sh`/`cmp.py`/`mk.py` compile variants of a small file with
  the logging cl and compare mnemonics; `run.sh` compiles a header text with r15c and prints libGTASA-style columns;
  `ia.py` scans the single-node priority nudges that give a wanted order; `an.py` classifies draft diffs).
