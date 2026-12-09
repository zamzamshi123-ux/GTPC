# FAKEMATCH triage with the exact models (fmtri)

Every open `cleanup` issue (125) put into one class, table in `~/.cache/gtasa-pc/nearmiss/fakematch-triage.txt`:
A (the tagged form is the original's) 13, B (fixed here) 7, C (impossible within the function's text) 11, D 82, and 12
skipped for activity in the last six hours. Four read-only helper agents read the issue threads, the tagged code,
libGTASA's line table and DWARF and the brief's models; every B candidate was compiled here.

Fixed (tags removed): #459 CameraUpdateZShiftScale (switch with both loads per arm, libGTASA's bracketed divisors),
#1937 VectorMultPoint/Vector/Vectors (libGTASA's row forms), #1877 _rpAtomicResyncInterpolatedSphere (libGTASA's
bracketed scale and radius), #2287 RwMatrixRotateOneMinusCosineSine (header RwV3dScale, libGTASA's row brackets),
#837 D3D9RenderPreLit (NotLit's statements written out; a call weighs 77 > 74 at f = 1 by #2452), #2145
CTaskSimpleUseGun::ProcessPed (flag false, set, then cleared, as the DWARF's location list). Narrowed: #2325 (only the pos
sums' extra brackets left), #1157 (EventHandler.cpp's pad isn't needed on current main: 4c2610 matches with 0 to 38
declarations added).

Measured and dropped:
- Android's include list replaced #802's AudioEngine pin on d96888161, but after #2465/#2473 it's 70 bytes off in
  4e6c30 again: an include list moves count-fragile functions like any pad, so it's luck, not a fix.
- Android's include lists for PedGroup.cpp (pad 0 is 9 bytes off; only pad 5 matches) and Stats.cpp (pad 0 is 1 byte off;
  31/64 pads match) don't supply the counts either (#1602, #1259, #2086 posted as C).
- Moving CHandShaker into Camera.h flips 518500, 5f8180, 5bd830 and 52fe10; moving CTaskSimpleHitFromBehind/HitWall into
  TaskAnims.h flips 518500 and 5f8180 on current main.
- CPlaceable::GetPosition as the original's out-of-class if/return (libGTASA rows 129/139 at column 5) breaks 28 matched
  functions, CHeli::ProcessControl by 1478 bytes and PickNextNodeToFollowPath by 1203: the unused-locals tags that lead
  points at (#831, #1270, #1328, #1790, #2099) need that package re-matched as a whole.
- #1525: the list walks as `while` lift sub_710ba0's weighted cost from 39 to 67 (limit 74), not enough.
- #973: the commute log shows why the tagged header order is the original's (symptom file of the same time).

## The table

```
# FAKEMATCH triage (zsrv fmtri, 2026-11-14), every open cleanup issue
# issue | function | class | one-line reason   (A=original's form, B=fixed naturally, C=impossible in the function's text, D=undetermined)
# [posted] = proof comment posted on the issue. #2426 is closed (solo38). Agents' full evidence: build/fmtri/out-g{1..4}.md in .wt/fmtri.

#454 | CColSphere::IntersectRay (40ff20, fixed), CRope::Update (draft), LiesInsideBoundingBox (5f3880), IsEntityBlockingTarget (5f3970) | D | IntersectRay is done; the two PedGeometryAnalyser sites' x/y order comes from how a split vector is numbered in C2's later pass, and the original's Vector.h (MagnitudeSqr defined after the class) hasn't been measured at these sites
#457 | BMPWriteRow (rtbmp.c, called by RtBMPImageWrite 7ce990) | D | lead: Android's BMPEncode/BMPWriteBits tree with static BMPWriteRow may push it past VC6's budget; marginal, not tried - check with ida/vc6/sim.py first
#459 | CameraUpdateZShiftScale (7ee200) | B | fixed in PR: switch with both loads per arm and libGTASA's bracketed divisors ((RwReal)1) / (camera->farPlane) (r15c reproduces the rows); tag removed
#492 | CCopPed::AddCriminalToKill (5ddeb0) | D | PR #2363 matched the line table's layout; left: `!(h <= 0.0f)` (provably the original's sense) and the codeless `else return -1;`.
#529 | SkinAtomicConstructor (7c6a80) | D | Android's revision writes the assignment (row at its `=`), but no assignment spelling gives VC6's `add ecx,eax; mov [ecx],0`; the PC revision's text is unknown.
#533 | RpAnimBlendAllocateData (4d5f50) / CAnimBlendClumpData() throw() | C [posted] | The missing EH comes from how RpAnimBlend.cpp was built (/GX-), not from the function's text.
#563 | d3d9vertexdeclaration.c walking copies of mem (InstV3d, InstV3dComp, InstV2d, InstIndices, InstIndicesRemap) | A [posted] | the issue's premise (cl 13's frame) is gone. Under the original's own compiler, stepping `mem` and `mem + i*stride` are both measured wrong, so the original walks a separate pointer, which is what the tagged code does.
#614 | CCarFXRenderer::InitialiseDirtTexture (5d5bc0) | D | the binary proves an alpha statement that cl folds to nothing; no witness records how it was spelled
#628 | CClumpModelInfo::SetClump (4c4f70) | D | the original's text is Android's flat sum (columns), but no flat sum of OUR loop gives the order; the difference is in how the three address temporaries are created, not in the sum
#775 | CGenericGameStorage::GetCurrentVersionNumber (5d0f50) | C [posted] | the strings are `__DATE__`/`__TIME__` values of a 2005 build. They can only come from the compile clock, which
#795 | CClothesBuilder BlendTextures CLAMP8 (5a5820/5a59c0/5a5bc0), ConstructTextures locals (5a6040) | D | The original's clamp isn't in Android (no clamp at all on ARM). ConstructTextures' DWARF is the mobile version.
#798 | CClouds::VolumetricClouds_Create (clouds.cpp position copy) | D | the allocator log shows the original made no shared address for ms_vc.pos[i]; nothing shows the copy's text
#802 | AEPoliceScannerAudioEntity.cpp's AudioEngine pin | C | Android's include list (with PC/SoundBankSlots.h) removed the pin on d96888161 but no longer matches after #2465/#2473 (70 B in 4e6c30): AudioEngine's number is a declaration-count effect, not function text
#811 | CMenuManager::UserInput arrow keys (57fd70) | D | A naming problem. The working inline form needs two CPad method names, and only one has an Android name.
#821 | resmem.c free-block tests `~flags & rwRESHEAP_BLOCKUSED` (_rwResHeapAlloc/Realloc/Free, splitBlock) | A [posted] | Android's `!(flags & 1)` is no evidence (r15c compiles `!`, `~` and `== 0` to identical rows and code), and only a complement in the source gives VC6's `mov; not; test dl,1`.
#831 | CShadows::StoreShadowForPedObject (707b40) three unused ints | D | lead: original GetPosition is an out-of-class if/return (line table 129/139:5); the switch breaks 28 matched functions (CHeli::ProcessControl 1478 B, PickNextNodeToFollowPath 1203 B) - needs that package re-matched first
#837 | D3D9RenderPreLit (5da6a0) / D3D9RenderNotLit (5da640), CustomCarEnvMapPipeline.cpp | B | fixed in PR: NotLit's statements written out in PreLit (#2452: a call has weight 77 > 74 at f = 1); __forceinline helper gone
#853 | AEPoliceScannerAudioEntity.cpp's twenty-name pad | A | already resolved: no tag left (pad removed); solo72 commented 15:23, so no post from triage
#877 | CBoat::PreRender propeller loop (6f1180) | A [posted] | The binary's test for 8 and the immediates 10, 11, -1.0f must be in the source: cl 13 doesn't peel loops or fold induction variables.
#878 | CPlantMgr::UpdateAmbientColor (5db310) | D | the PC asm adds all three 64s before any clamp, while libGTASA's rows put each colour's add and clamp in one column-3 statement. No per-colour statement tried reproduces PC's grouping.
#967 | d3d9rendst.c setters + LastMaterialFlags | A | already resolved by #2461 (setters static, no tag left); solo72 commented 15:23, so no post from triage
#973 | CPhysical::GetLightingFromCol (5447b0), TimeCycle.h's getter order | A [posted] | commute log: the 3 calls rank 803.6760+decl order; flat R+G+B (line table) gives B,R,G only with Green declared before Red - the tagged header order
#983 | CTaskComplexLeaveCar::CreateNextSubTask door switch (6419f0) | D | Left: the door set in each case's else. The door moves are line-0 rows on ARM; there's no Steam row.
#993 | D3D9DeviceSystemStop / D3D9System MXCSR `__asm` (d3d9device.c) | D | only the MXCSR asm is left (statics and the standards test are fixed). It's very probably the original (RW inline asm), but that every C/intrinsic spelling narrows to a byte op is measured, not modelled.
#1032 | _rwD3D9LightsEnable's disable loop (D3D9lights.c) | A [posted] | the other parts are resolved (__inline untagged #2258, D3D9VertexElementSortCB static). For the loop, the plain `for` premise is refuted under the original's own compiler. The if + do-while is the natural shape left, and RW's SDK writes do-whiles.
#1038 | CCarEnterExit::IsCarQuickJackPossible (64ef00) | D | Which bit of byte 0x429 the deleted test read can't be recovered from this binary. The tag is on a guessed name.
#1062 | replay.cpp's packets by offset | C [posted] | there is no class for the packets, and none can be named within the source rule. The bytes are the same either
#1067 | CPedStuckChecker::TestPedStuck (602c00) | D | the frame log proves the original stores m_pPlayerData into pEntity's own slot; no natural statement found
#1075 | CAutomobile::SpawnFlyingComponent (6a8580) | D | cl 13's front end folds any all-literal spelling in double (0x3dda740e); the original's 0x3dda740f needs a float rounding between steps, which only a non-literal form gives
#1082 | CPopulation::PickRiotRoadBlockCar (6144b0) | D | The source of `test edx,edx; jl` on the strength-reduced index (2*C) before the byte compares isn't found.
#1118 | CRunningScript::ProcessCommands0To99 (465e60) | D | the DWARF says Android's names are right; the original has one more front-end symbol before case 4, and nobody has found where it comes from
#1153 | CPhysical::ApplyCollision(CEntity *) (5435c0) three unused ints | D | needs +3 (mod 8) first-pool symbols. The DWARF and the inlines agree with ours, and the function uses no
#1157 | ComputePotentialPedCollideResponse (4c2610)'s placement workarounds | C | EventHandler.cpp pad removed in PR (B: 4c2610 now matches with 0-38 decls added); left: CHandShaker in Camera.cpp and the hit tasks in TaskCollisionResponse.cpp - moving them to Android's headers flips count-fragile 518500/5f8180/5bd830/52fe10
#1162 | CVehicle::SpecialEntityCalcCollisionSteps (6d0e90) | D | X-product operand order is a (#2355) minor-rank (temp number mod 8) problem; the original used GetMatrix() at least at the first site.
#1163 | CVehicle::AddWaterSplashParticles (6ddf60) | D | the IL must already hold Rain * -2 and the bound `1 - n`; libGTASA's columns don't show the line's shape
#1164 | CWeapon::TakePhotograph (73c1f0) ped distance | D | the original computes the ped distance inline (DWARF/rows); z above y comes from the difference temporary's late split numbering, which this statement's text can't change
#1208 | CPlayerPed::ProcessControl move-state block (60ea90) | D | The always-true test only cools the default call's block; what cools it in the original is unknown.
#1223 | CCam::Process_DW_CamManCam (51b120) heightOffset zero | D | the double-0 `fabs` test is PC-only. Android's DWARF declares `heightToleranceToAcceptLampPosts` at function
#1233 | CEventHandler::ComputePedCollisionWithPlayerResponse (4be7d0) | D | A dead `new` that left only an EH state. Its text can't be recovered.
#1259 | Stats.cpp's pad (ConstructStatLine 55a780) | C [posted] | ConstructStatLine follows string-literal symbol numbers mod 64 (#1999); Android's include list: pad 0 1 B off, 31/64 pads match
#1270 | CGlass::FindWindowSectorList (71afc0) three dead locals | D | same GetPosition if/return lead as #831 (journal 2026-11-09: 71afc0 matches with it, no pads); package breaks 28 matched functions
#1273 | CRunningScript::ProcessCommands700To799 (47fa30) cases 704/705 | A [posted] | the binary and the original's DWARF together show the failure arms set the function's temp_float to 0.0f and copy its bits, which is the tagged text
#1328 | FindPercDependingOnDistToLink (422620), GetAIHeliToAttackPlayer (42f3c0) | D | same GetPosition if/return lead as #831 (422620 matches with it); package breaks 28 matched functions
#1525 | CStencilShadows__ListEntities (711760)'s sub_710ba0 pragma | D | for->while on the list walks (#2460) lifts sub_710ba0's weighted 39 -> 67, limit 74 (needs f <= 0.074, model gives 0.088); still 557 B off; no Android text (PC-only)
#1600 | cHandlingDataMgr::LoadHandlingData (5bd830) via Init_overlay.cpp's pad | C [posted] | the deciding symbol is LoadHandlingData's first "DATA" literal, born on its 2nd statement (Android's text), so only the declarations ahead of it in the unit set its number; nothing in the function's text can move it
#1602 | PedGroup.cpp's pad (AllocateDefaultTasks 5f8180) | C [posted] | 5f8180 follows CTaskComplexSequence()'s symbol number in TaskBasic.h; Android's include list: pad 0 9 B off, only pad 5 matches
#1622 | CHud::DrawPlayerInfo (58eaf0) ammo x | D | the commute sort is by operand SIZE (doubled bracket = size 104 > 103), so the original's product was a bigger tree than HUD_X(32.0f); no Android text exists for this PC HUD
#1640 | CAutomobile::ProcessSwingingDoor (6a9d70) | B | not tried here: claimed by solo70 at 15:18; lead = DWARF's second outer orien[3] initialised {0,0,0} + Android's inner initialiser
#1684 | CPedGeometryAnalyser::CanPedJumpObstacle (5f1b00) | D | the DWARF fixes Android's three locals (no matrix local); the original has one more symbol (mod 8) ahead of GetPosition's temporary, and its source isn't in the function's own lines
#1689 | CAutomobile::VehicleDamage (6a7650) nRand narrowing and four pads | D | the narrowing (`and eax,3; test al,al`) has no natural spelling found. The four pads compensate nRand's +1 in
#1691 | BladeColSectorList (6daf00), SetFxEnvTexture (5da230), DoBoatSplashes (6dd130) | D | Three inline-weight tags. Each block's frequency differs from the original's, and the natural cause isn't found.
#1751 | ComputeEventSourceType (4abac0), UsePairedAttractor::CreateSubTask (638d30), AffectSecondaryBehaviour::ProcessPed (691320) | D | Three redundant stores that only show as register choices. Clang folds every such store, so ARM can't show them.
#1766 | umbrella: ScanBigBuildingList x (554b10), GetClockTime (590280), GetIsLineOfSightClear DiCo (56a490 x4), GeneratePedCreationCoors (44e790), cutscenecamera spline, hud.cpp (2031, 2382), Camera.cpp (1457, 3914), Vehicle.cpp (3897, 6865), DoBulletImpact (73b550 x2) | D | every site is a scheduler-region or #615-count effect (#2122/#2148) with no natural node source found yet; each needs its own count-before-form search
#1772 | _rwCPUHave3DNow (80dd00) signed features, (1 << 31) | A [posted] | C's conversion rules plus the original compiler's measured behaviour leave only a signed AND. `0x80000000` is unsigned int, so any unsigned operand makes the `&` unsigned, and VC6 turns that into `shr eax,1Fh`.
#1790 | CEntitySeekPosCalculatorXYOffset::ComputeEntitySeekPos (6946a0) seven dead locals | D | same GetPosition if/return lead as #831; package breaks 28 matched functions
#1803 | - | skip | skipped: claimed/answered in last 6 h (solo52)
#1855 | CCamera::ImproveNearClip (516b20) | D | the remaining bracket works as a +1 count (any one of three identical calls, two is 33 off, three 7). PC's function differs from Android's (PLANE before HELI, its own clamps), so Android's text can't supply the node.
#1877 | _rpAtomicResyncInterpolatedSphere (7491f0) | B | fixed in PR: libGTASA's bracketed scale ((recipTime) * (position)) and fully bracketed radius; the end-radius-only bracket gone
#1893 | RwTextureCreate (7f37c0) refCount before filterAddressing | A [posted] | libGTASA's line table puts `refCount = 1` (1914) before `filterAddressing = 0` (1916): the tagged order is the original's (fmw, 2026-11-14). TextureDefaultMipmapRead is static now (fm2).
#1936 | RtSlerpGetMatrix (7ebf40) `(spSlerp->angle) * nDelta` | A [posted] | libGTASA's columns prove the bracket round the lone member: the `*` sits 7 columns after `angle` (one `)` between), and an unbracketed product puts it 6 after.
#1937 | VectorMultVectors / VectorMultPoint / VectorMultVector (bavector.c) | B | fixed in PR: VectorMultPoint/Vector/Vectors in libGTASA's row forms (scale first, x = ((x) + ( (scale) * (m)))); tags removed
#1973 | _rxD3D9SkinInstance (7c8d60) unlock through firstHeader | D | no source witness (D3D9 skin driver absent from Android, no Steam pair). Several texts match (`firstHeader` copy, `void **ib = &...`), and none is evidenced.
#1985 | CAutomobile::ProcessSuspension (6afb10) | D | the rhino product's operand order follows C2 temporaries numbered over the whole function; the original has one paren node fewer or two to three more than our text, and nothing in libGTASA's DWARF differs from ours to supply that
#2012 | BreakObject_c::SetBreakInfo (59d7f0) triId uint32 | D | the DWARF says int32 (solo13). The base/index order of the first loop's stores is decided function-wide (removing
#2035 | GetTexturePoolsMemoryUsed (730660), RwCam.cpp (cl 13) | D | a PC-only function (no Android text, no Steam row). The colouring model explains why the current form works, but no natural loop has been shown to give the counter a range that doesn't cover the global load.
#2038 | CCheckpoints::Update (7229c0) distSq/sizeSq/minZ | D | the adds are ranked by strength-reduced `tv` numbers mod 4, which only statement-level code moves (solo4). The
#2045 | _rwTextureOpen (7f3ea0) freelist declarations placed by symbol number | C [posted] | a symbol-number effect that depends only on how many symbols are declared ahead of the two freelists (RW's internal headers in the original), which nothing in _rwTextureOpen's text renumbers.
#2086 | Stats.cpp (55a780) and Init_overlay.cpp (5bd830) declaration pads | C [posted] | both pads follow literal symbol numbers set by declarations ahead (Stats: Android's includes still need a pad; Init_overlay is PC-only)
#2099 | CEntity::PreRender (535fa0) folded pGeom | D | same GetPosition if/return lead as #831 (535fa0 among those it moves); package breaks 28 matched functions
#2101 | CTrain::DoTrainGenerationAndRemoval (6f7900) 22 unused ints | D | the original has a different symbol count (window 20-24), and the DWARF has no candidates (solo18).
#2103 | ChoosePoliceCarModel (421980), SetupHousePeds (5965e0), HeliChaseCam (51a740) bracket + gHCM placement | D | GetRandomTrueFalse's PC body (`< RAND_MAX/2`, not Android's `& 1`) and its callers' forms aren't settled. Plus a bracket and a symbol-number pad.
#2104 | CCarCtrl::PickNextNodeToFollowPath (427740) 15 unused ints | D | needs 11 or 13-17 more symbols, and its siblings 426ef0 and 42de80 move together, so the cause is shared. The
#2113 | CMenuManager::ProcessFileActions (578d60) | D | Needs a second, codeless reference to the byte constant 1 in the save case. The repeated store is one guess.
#2116 | CPhysical::ApplyCollision(CPhysical *) (548680) dead CVector temporary | D | needs a count with period 32. ch3 showed that Android's `TurnMassA/B` given the cross-product terms (as 54a2c0
#2129 | CCarCtrl::GenerateCarCreationCoors2 (424210) | A [posted] | Both orders are plain code. The line table allows ours, and cl 13's allocator rejects Android's (data flow, not a count).
#2145 | CTaskSimpleUseGun::ProcessPed (62a380) | B | fixed in PR: flag = false, set then cleared inside the blocked test (DWARF location list const 0 then 1); tag removed
#2149 | CCarCtrl::TestCollisionBetween2MovingRects (425b30) | D | The DWARF rules out the tagged spot (lines 3688-3693 are consecutive). Where the 1.0f's load comes from is still open.
#2151 | ComputeRouteRoundEntityBoundingBox (5f3dd0) three named locals | D | the function wants 3-4 more valued locals plus one C2 temp. The DWARF has none of iStartSide, iTargetSide or
#2155 | CBike::ProcessControl (6b9250, draft) | D | the frame model shows the product lives in fAdhesiveLimit's slot, and the DWARF has fSteerLimitNotSkid in that block; the columns fit neither name
#2163 | CPed::ProcessEntityCollision (5e2530) `(fHitGround = Magnitude2D())` | A | line 3865 columns 7/71/86/90 fit (fHitGround = Magnitude2D()) exactly (Android text gives 7/57/72/76); not posted - solo70 replied 15:26
#2165 | CVehicle::DoHeadLightBeam (6e0e20) | D | libGTASA's DWARF and rows rule out the tagged local (two macro lines, no `alpha`); every expression form of the alpha tried is 319 off
#2167 | _rwD3D9RenderStateOpen/Reset's inlined cache-clearing helper (d3d9rendst.c) | D | the budget windows prove a separate charged helper (~237 nodes) exists, but not its name, extent, `__inline` or which two-unit spelling. The binary is silent between them.
#2181 | - | skip | skipped: forleak #2460 today
#2182 | CPedPath::CalcPedRoute (453690) | D | Needs a statement naming StartCoors.z alone. NodeCoors is declared (pedpath.cpp:38) with no location, and a dead store leaves no row.
#2193 | CTaskSimplePlayerOnFoot::PlayerControlFighter (687530), CTaskSimpleSwim::ProcessControlInput (688a90) | D | libGTASA's rows say getters at every site (fmw), so the direct reads are a count; the symbols they remove must come from elsewhere, likely the getters' header form
#2194 | CPad::GetWeapon (540180) / ResetAverageWeapon (541290) | D | All that's known is the cost window (early ≤ 73 with a NULL argument). The chain is one form inside it, with no witness either way.
#2197 | CHud::DrawCrossHairs (58e020) | D | Three count/bracket effects (symbol pool, frame references, scheduler region brackets #1766). The mobile function is a different shape.
#2205 | Camera.cpp's ArrestPad (ProcessArrestCamOne 518500) | C [posted] | the loop latch's load order follows the numbers mod 64 of TheText and of the "BUSTED" literal (first used at
#2206 | CBrightLights::Render (7241c0) Angle local | D | the product pairs need one more C2 temp ahead. The DWARF has no Angle (only X/Z at 2035/2036, with CMaths::Sin
#2216 | CCam::Process_AimWeapon (521500) StickAlphaOffset's `= 0.0f` | D | the DWARF can't show an initialiser (no rows 1845-1849), and mobile's stick code differs from PC's.
#2237 | CTaskComplexSmartFleePoint::ControlSubTask (65c1e0) | D | The line table favours the tagged two copies, but spare lines elsewhere in the function keep it short of proof.
#2238 | CVehicleModelInfo::CreateInstance (4c9680) | D | The DWARF rules out the split tests (one test at 831, one GetFrameFromId at 835:19, NULL test 837). The 5th pParentFrame reference needs another source.
#2239 | CCam::Process_Cam_TwoPlayer_InCarAndShooting (519810) | D | PR #2372 moved the declaration to 8074 (the DWARF's line). Left: the zero's place. A constant store leaves no row.
#2244 | CEntity::IsEntityOccluded (71fae0) | D | The DWARF rules out three arms anywhere (all six corners' calls at N/N+2/N+3). bVisible needs priority > tv998's 50 from a natural `||` form.
#2246 | CCamera::TryToStartNewCamMode (51e560) | D | The line table rules out the two ifs (one-line `||` + return on 15766-15767). The shared-tail order needs another source. Steam rules out case order as the lever.
#2251 | CPed::MakeTyresMuddySectorList (6ae0d0) | D | Needs one symbol fewer ahead of the sums. The DWARF's missing GetBaseVehicleType at the bike test is suggestive but not proof (GetNextPtr is missing too).
#2252 | WinMain (748710) | D | Two copies vs one shared body isn't decidable. Steam's WinMain is a revised source, so it can't serve as witness.
#2264 | CTaskComplexFollowNodeRoute::CalcGoToTaskType (66ebe0) | D | tested: no reference = 1 B off at +c0; Android's initialised vec_to_current = 262 B off; needs a natural source of 1-2 C2 temps
#2265 | _rpD3D9VertexDeclarationInstV3dMorph (753b60) bracketed scale product in three x blends | D | the three cases need different operand ranks from identical-looking statements. No witness (no Android D3D9 driver), and no evidenced source difference between the cases.
#2269 | CWeapon::FireSniper (73aac0) | D | A flag test with identical arms existed until register allocation. DWARF: the scale is its own line at 2430, not inside the test.
#2275 | MatrixMultiply (7f12f0) brackets found by search | D | lead (low confidence): every product bracketed + outer pairs, pos.x last (libGTASA rows); columns can't tell ( from space; needs per-variant VC6 commute logs
#2287 | RwMatrixRotateOneMinusCosineSine (7f1d00) | B | fixed in PR: header RwV3dScale + libGTASA's vLeading/axis row brackets (the vLeading pairs are the deciding part); invented macro gone
#2291 | CameraSync (7ee5a0) / CameraBuildPerspViewMatrix macros and pos.z brackets | D | libGTASA shows the original body used the vector MACROS (single-column rows) and RwV3dDotProduct(&pos, &at) for pos.z. So the 8 extra nodes are in text we can't see: the macros' own text (constrained by CameraBuildPerspClipPlanes, which rejects the simple versions) or the scale statements' constant prefix.
#2302 | CAEVehicleAudioEntity::ProcessAIHeli (4fee20) | D | needs six #615 nodes before xy_normalised (and one in the Apache arm); libGTASA's locals are identical to ours, so there's no named-float source
#2303 | CPed::PositionPedOutOfCollision (5e0820) | D | The DWARF rules out the folded tests (the comparison sits at the car block's first indent, 1247:8). The needed coldness matches the (#2460) leak of the `for (int i = 0; i < 4; i++)` at Ped.cpp:1214 (at 5c261e719).
#2325 | VectorMultPoints (7ed670) extra brackets for the 12-node count | D | narrowed in PR (up/at rows now libGTASA's form); left: the 2 extra pairs on each pos sum - libGTASA's ((image) + (pos)) is 130 B off; needs VC6 sched log of that form
#2329 | CAEVehicleAudioEntity::ProcessDummyJet (501960), ProcessPlayerJet (501650) | D | one #615 node is needed between the fild and the fmul; no cast/type/constant spelling gives it, and libGTASA has no local for the ratios
#2331 | CRadar::DrawEntityBlip (587000) runway dir | D | the rows fit both `float dir = airstrip_table[...]` and the bracketed form, depending on the if's spacing
#2335 | CAEPedSpeechAudioEntity::RequestPedConversation (4e50e0) | D | the DWARF has no PedSpeech1 local (just RelativePosition) and inlines both GetAllocatedVoice calls at 912; on PC both are direct calls with equal major rank, ordered by something the function's text doesn't hold
#2340 | - | skip | skipped: solo33 today
#2344 | CCollision::ProcessColModels (4185c0) | D | the radius temporary needs +1 (mod 4) and the steps aren't additive; libGTASA's rows show both statements unbracketed, and its DWARF holds nothing else this function lacks
#2345 | - | skip | skipped: solo53 claim today
#2351 | CRunningScript::ProcessCommands1200To1299 (48b590) nine unused ints | D | the late-pool hash of vecDiff2D's split members needs ≥9 more symbols across a 100-case switch. Android has no
#2356 | CPlayerPed::ProcessAnimGroups (6098f0) | D | (#2355) says no order or count can beat the forwarded call (803 vs 102). The DWARF puts the declaration and the sum on consecutive lines (2246/2247), so the original avoided forwarding some other way.
#2371 | CPlane::PreRender (6c94a0) ten unused ints and a bracket | D | solo18 showed both tagged forms aren't the original's. The original's spellings (constant-first propeller
#2387 | - | skip | skipped: solo36/47 today
#2390 | CCustomCarEnvMapPipeline::pluginEnvMatStreamWriteCB (5d8cd0) | D | Only the NULL-path copy's spelling is open. Every candidate compiles the same, and no witness exists.
#2396 | - | skip | skipped: solo54 claim today
#2397 | - | skip | skipped: solo36 today
#2403 | CWeapon::DoBulletImpact (73b550) VecTarget | D | the bytes need an inline constructor that writes through `this` (EH alias group), and the arguments are unknowable since the variable is dead
#2429 | - | skip | skipped: opened today
#2433 | - | skip | skipped: opened today
#2437 | - | skip | skipped: opened today
#2443 | - | skip | skipped: opened today
#2448 | - | skip | skipped: forleak #2460 today
```
