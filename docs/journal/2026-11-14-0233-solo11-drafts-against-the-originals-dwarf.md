# 2026-11-14: solo11, game drafts against the original's DWARF and line table (part 1)

**Done.** Started reading the game drafts, closest first (solo6's masked ranking), against libGTASA.so's DWARF
(`../gtasa-android/tools/locals.py`) and its line table with columns (`tools/lines.py --cols`), with candidate lines
compiled under r15c clang where a column was in doubt.

| Function | What the debug info showed | Result |
|---|---|---|
| `CTaskSimpleStealthKill::ProcessPed` (62e540) | `vecDelta` sits in a lexical block from the SetFlag call to the end; line 10260's columns (5, 13, 17) are `if(m_pAnim \|\| !m_bAnimAdded)`, which r15c reproduces exactly (Android's `== 0 && ... return false; else` gives 5, 18, 21) | Matches with the body nested in that `if` |
| `CTimer::UpdateVariables` (5618d0) | One local, `millisecondsElapsed`; no clipped local (the clamp is in 377's `+=`); `SetTimeStep(CMaths::Min(...))` on 394 | Written so, with the clamp as `MIN(300, x)` (gives the original's `jbe`; `MIN(x, 300)` gives `jb`). Still 34 bytes, the tail's threading |
| `CTrailer::SetupSuspensionLines` (6cf1a0) | One function-level `int16 i` for both loops; pParentFrame holds the node (r11) and pFrame walks the parents (r6), by the DWARF's locations and the columns of 196 and 201 | Written so, still 25 bytes |
| `CPedAttractorManager::IsApproachable` (5ea220) | Android's form: d = DotProduct (1761), fDist = DotProduct - d (1765:44 is a subtract), fDot by DotProduct | Nothing new: those forms are in its comment (15 bytes) |
| `CTaskSimpleGangDriveBy::LookForTarget` (627600) | Each side style has its own `else if` (8266, 8273, 8281); clang merged the three into 8289's, as cl does in the original | No change; the draft's fall-through stays the closest |
| `pluginEnvMatStreamWriteCB` (5d8cd0) | `pData` local (1218), no GetEnvMapPipeDataPtr inline, and a block with an unused `tempData` (1225) round the copy | No change; the original's PC branch is still unexplained |
| `CWorld::TestForBuildingsOnTopOfEachOther` (563950) | Ten lines between posn2 (4739) and the inner GetNextPtr (4750): code Android's build dropped | No change |
| `CVehicleModelInfo::PreprocessHierarchy` (4c8e60) | The extra-atomic arm on Android has pAtomic1/pAtomic2 and GetSecondObject, which the PC asm doesn't | The binary wins; no change |

**Learned.** Two symptom files: a DWARF lexical block round the rest of a body is an `if` (2026-11-14-0233-a-dwarf-*),
and MIN with the constant first compares with `jbe` (2026-11-14-0233-min-*).

**Next.** The rest of the ranking.
