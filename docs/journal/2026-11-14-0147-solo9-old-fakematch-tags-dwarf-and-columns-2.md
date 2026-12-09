# 2026-11-14: solo9, the pre-2026-11-12 FAKEMATCH tags against the original's DWARF and line-table columns (part 2)

**Done.** Continued the pass of 2026-11-14-0130 (the same method: `../gtasa-android/tools/locals.py` and
`tools/lines.py --cols` on libGTASA.so, with candidate lines compiled under r15c clang where the columns were in doubt).

| Tag | Function | What it came to |
|---|---|---|
| #702 | `COctTree::empty` | Untagged. The original's empty() has a loop counter of its own (OctTree.cpp:104) and the loop's rows (104-109), and no inlined RemoveChildren. Closed. |
| #523 | `RpUVAnimKeyFrameStreamGetSize` (7cc9d0) | Fixed. The DWARF has a size local (251). Line 260's columns (`+=` at 10, the call at 13, customData at 86) are exactly what r15c gives for `size += _rpUVAnimCustomDataStreamGetSize(...)`, and the 4 is added on 263. Written as `size = sizeof(RwInt32); size += call; size += frames;` (fmrw's three statements), which matches under VC6. Closed. |
| #1731 | `CTaskComplexKillPedOnFoot::CreateFirstSubTask` (62b490) | Untagged. Line 5354 starts at column 7, the m_bStoppedMoving read spans 21-65 and the `&&` after it is at 67, which leaves exactly `pPlayerPed && ` (14 characters) ahead of it. So the second test is the original's. Closed. |
| #492 | `CCopPed::AddCriminalToKill` (5ddeb0) | Half fixed. The line table has one test over 584-589 with an early return, the health test at one tab round only the search loop (608 at two tabs), and the index test back at one tab (614) round the rest. Written that way it matches with an `else return -1;` on the health test (new symptoms file). The `!(<=)` and that else stay under the tag. Open. |
| #1164 | `CWeapon::TakePhotograph` | Stays. The ped distance is Android's inline `(ped - cam).Magnitude()` (Vector.h:178 rows) and the DWARF has no vecDist. Commented. |
| #454 | PedGeometryAnalyser's two sites | Stays. Both call the inlines (MagnitudeSqr, DotProduct rows). Commented. |
| #628 | `CClumpModelInfo::SetClump` | Stays. The three `+` are evenly spaced (30, 39, 48), so it's a flat four-term sum. Commented. |
| #1766 | `CRenderer::ScanBigBuildingList` (554b10) | Stays. sectorCentreX and Y have identical columns, so they're written the same way. Brackets on both also match, but those are still brackets cl needs. Commented. |
| #1751 | `CEventSource::ComputeEventSourceType` | Stays. Commented (in part 1). |

**Learned.** A bit-field read's row can sit at the start of the whole member expression, not at the member's name:
5354:21 is where `pPlayerPed->GetPlayerData()->m_bStoppedMoving` starts. Then its length up to the next `&&` checks the
reading. A literal return is needed where the original's path reaches the constant exit and ours reloads a spilled
local (docs/symptoms/2026-11-14-0147-*).

**Next.** The parenthesis tags (#1622, the rest of #1766) where Android's text is the same expression, and #1208 and #983
(switches) with the line table.
