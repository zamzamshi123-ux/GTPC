# 2026-11-15: three numbering requirements against the DWARF and Android (num2)

**Done**

- 588050 `CRadar::DrawBlips`: the exact requirement, measured with ida/pool's sym/free hooks. Pass 1 numbers 33
  locals-class symbols (0-31 and 448). The inliner fills 449-479, and the first inlined
  TransformRealWorldPointToRadarSpace (the "you are here" copy; the north and cursor copies stay calls) takes temp.x at
  479, the last free slot of that pool, so it has no slack at all. radarPt.y isn't split until the batch after inlining
  ($604). The squares come out in the original's order only with 4 or more locals-class symbols HELD (an inlined callee's
  named local, a kept parameter or return temporary) between that temp.x and the post-inline split, and none ahead of it.
  Probes of 1-6 `screenPt /= 1.0f;` (operator/= holds its `oof`) after FindPlayerHeading confirm it: 3 give y $607 and 4
  give $736, while temp.x stays $479. In that window the DWARF's locals and inlines are ours one for one. Android's
  waypoint `DisplayThisBlip(RADAR_SPRITE_WAYPOINT, Order)` (the DWARF has nIndex = const 41) frees a number, but it sits
  ahead of temp.x, and it changes the code (613 bytes). Android's colour select changes the code as well. So the four
  symbols would have to be in PC-only code, where there's no evidence. Notes only.
- 7086b0 `CShadows::CastShadowEntityXY`: the triangle test now uses Android's
  `CMaths::Abs(pColData->m_pTrianglePlaneArray[Tri].GetNormalZ())`. The DWARF's Tri block has no `plane` local and
  inlines GetNormalZ. It gives the same 19 masked instructions. line-diff pairs every line of the three edges and the closing cuts
  with Android's text at libGTASA's columns, so no backed text change is left in them for the relative list x / list y
  shift that symptom 0942's rank model asks for.
- 4caea0 `D3D9RasterClearGeneric`: no backing can exist for the 3 symbols wl11 measured. libGTASA has no D3D9 driver,
  Android has no source for it, and the SDK's release rwcore.lib keeps no local names.

**Learned**

- Split members of one variable can get their numbers far apart: DrawBlips's radarPt.x is split while an inlined
  operator= is expanded, but radarPt.y only in the batch after inlining. So y is pushed by every symbol held during
  inlining, and x is not.
- A pool's last slot taken fresh looks like a "reused" number in the commute lines. Check the sym log before you reason
  about free lists.
- While /tmp/claude-1000 was over quota, every Bash call lost its output, though the commands still ran. Writing the
  output to a file in the worktree and reading that file worked around it. Wine printed `file_set_error` but kept
  working. line-diff needs `TMPDIR` pointed at the worktree, because it leaves an 8 MB temp directory behind on each run
  (about 29,000 of them are in /tmp/claude-1000).

**Next**

- DrawBlips needs evidence for PC-only code that holds 4 symbols during inlining after the "you are here" transform.
  7086b0 needs a backed form that shifts its list x pair against the list y pair inside the first and third edges.
