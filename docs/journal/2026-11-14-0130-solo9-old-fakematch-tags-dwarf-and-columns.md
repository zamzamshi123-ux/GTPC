# 2026-11-14: solo9, the pre-2026-11-12 FAKEMATCH tags against the original's DWARF and line-table columns (part 1)

**Done.** Went through the open `cleanup` issues created before 2026-11-12, skipping pads, zsrv's and zyqvolt's files and
anything claimed. Most had already been logged on 2026-11-13. What was new for them is reading libGTASA.so's DWARF
(`../gtasa-android/tools/locals.py`) and its line table with columns (`tools/lines.py --cols`), and checking the
columns by compiling candidate lines with r15c clang.

| Tag | Function | What it came to |
|---|---|---|
| #1712 | `CShadowCamera::SetCenter` (705590) | Untagged. The DWARF declares `RwV3d *camPos` at 203, and the copy's `=` is at 205:13, `*camPos = *center;`'s column. Renamed `pos` to `camPos`. Closed. |
| #779 | four garages.cpp functions | Untagged. The DWARF declares `CGarage *pGarage` in ChangeGarageType, DeActivateGarage, ActivateGarage and IsGarageOpen. Closed (pText was untagged in #2093). |
| #613 | `IsDummyPointerValid` (532730) | Untagged. The DWARF has `IsDummyPointerValid_NotInWorld` inlined into it at Dummy.cpp:120, so the original calls it; Android's `bValid` body isn't the original's. Closed. |
| #1095 | `CPedGeometryAnalyser::IsWanderPathClear` (5f2f70) | Untagged. The columns of the ends' loads (1553:26, 1554:22) and of the call's two copies (1573:6/36/54) are exactly what the tagged form gives under r15c clang, and Android's form doesn't fit. Closed. |
| #1793 | `CHeli::TestSniperCollision` (6c6890) | Fixed. Line 1656's columns put the constant first, and `-0.05f + CGeneral::GetRandomTrueFalse() * 0.1f` matches with no bool local. Closed. |
| #470 | `CGeneral::GetATanOfXY` (53cc70) | Fixed. Each divide is on a line of its own, ahead of its ATan's line. `Value = -X / Y; Value = ... ATan(Value);` with Android's signs matches. Closed. |
| #917 | `CRadar::SetupAirstripBlips` (587d20) | Fixed. The line table has Android's condition and `airstrip_blip = 0;` (2501, 2504:19), and Android's form now simply matches. Closed. |
| #878 | `CPlantMgr::UpdateAmbientColor` (5db310) | Stays. The conversions are alone on 305-307 and each `+64` and clamp is on 310-312. The three `+= 64` first and then the three clamps match, but that's a reordering against the line table. Commented. |
| #1067 | `CPedStuckChecker::TestPedStuck` (602c00) | Stays. Android's nSolution flag is 7 bytes longer, and the m_pPlayerData load is unexplained. Commented. |
| #614 | `CCarFXRenderer::InitialiseDirtTexture` (5d5bc0) | Stays. There are three spare lines after the blue store, room for an alpha statement at 261, but nothing shows its spelling. Commented. |
| #1751 | `CEventSource::ComputeEventSourceType` (4abac0) | Stays. The DWARF and columns show the original's assigned `iSourceType` and else-if chain, but the redundant else store leaves no row. Commented. |
| #1790, #1270, #1153, #831, #1328, #1684 | dead or extra locals | Stay. The DWARF lists none of the extra locals, so they aren't the original's. Commented on each. |
| #1082, #798 | | Looked at, nothing new found. |

**Learned.** Two symptom files: the DWARF lists the locals and inlined calls Android dropped
(docs/symptoms/2026-11-14-0129-*), and a row's columns give an expression's shape when candidates are compiled with r15c
clang (2026-11-14-0130-*). Under r15c, a call's row is at its callee's first column, an argument's copy at the argument's
first column, and a conversion at its operand's.

**Android differs.** In #779, #613, #1712 and #1793 the original's binary shows a form Android's text doesn't have
(pGarage locals, the NotInWorld call, the camPos local, the constant-first sum, each quotient in Value first). Android's
build may match either way, but its text could take the original's forms.

**Next.** Go through the rest of the list the same way: the order and parentheses tags (#454, #628, #1622, #1164, #1766)
and the remaining locals.
