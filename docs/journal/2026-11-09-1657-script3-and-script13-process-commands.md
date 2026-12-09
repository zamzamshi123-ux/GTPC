# 2026-11-09: ProcessCommands500To599, 700To799 and 2600To2699 match; 2500To2599 a draft (#65, #63)

**Done:** the maintainer's two work-in-progress branches had already landed (#1144, #1145), so there was nothing to
cherry-pick. `ProcessCommands2600To2699` (479da0) matches: case 2606's frame came right once cases 2613, 2622 and 2624
share Android's function-scope `CVector vec` again (2622 reuses it for the ped's position and adds into `vec2`), as in
the symptom about a local shared by two cases. It also needed `CVehicle::ms_forceVehicleLightsOff` as `bool8` (its
alias rows in script.csv and Game.csv follow the new decoration; #1145 had it but lost it when it landed) and case 2629's
`fMult > 0.0` against a double. `ProcessCommands500To599` (47e090) and `700To799` (47fa30) match from Android with PC's
differences, the latter done in parallel in a second worktree and cherry-picked. script3.cpp's three out-of-line inline
copies in front of it, 47e050 (`CColPoint::GetSurfaceTypeB`), 47e060 (`CAnimManager::GetNumAnimAssocDefinitions`) and
47e070 (`CCutsceneMgr::SetCutsceneOffset`), filed under script2.cpp, are accepted from script3.cpp. Labels renamed:
`CScriptThread__locateCar` and `cutsceneSetPos` to their Itanium names.

**Learned:** the compare flag's stores give each case's source form, and fixing them fixed the cross-jumped tails of the
whole switch; a zero register in the prologue is a zero-initialised local reaching a use; inline counts in shared
headers flip `CTrain::AddNearbyPedAsRandomPassenger`, 4c27d4 and `CStats::ConstructStatLine` (symptom files of this
time). For frames, toy compiles showed slot order follows use counts, not declaration order: three arrays of one case
in any declaration order give the same slots.

**Left:** `ProcessCommands2500To2599` (47a760) is a draft: every case is the original's code, but the frame is 0x164
against 0x168 (vecDiff and ZoneLabel share a slot; the original groups the 12-byte locals at 0x24 and gives ZoneLabel a
slot of its own). Next: work out cl's slot order from toys with more cases, or try which cases in the original shared
`vec` or other locals. sub_481040, sub_481050 and sub_481080 are script4.cpp's inline copies (they sit in front of its
first function, and nothing calls them), so they stay in asm for that chunk.
