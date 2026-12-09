# 2026-11-14: solo13, the game FAKEMATCH tags opened since 2026-11-12 against the original's DWARF and line table

**Done.** Went through the open `cleanup` issues created since 2026-11-12 on game code, skipping RenderWare, pads,
zyqvolt's files (audio, script), zsrv's Vehicle/Automobile/Bike/Collision files and live claims (zsrv's dconst agent had
#2132 and #2189). The method is solo9's (2026-11-14-0130): `../gtasa-android/tools/locals.py` and `tools/lines.py --cols`
on libGTASA.so, with candidates compiled under r15c clang where a row was in doubt. Each issue got a comment with what the
debug info shows.

| Tag | Function | What it came to |
|---|---|---|
| #2217 | `CTaskComplexKillPedOnFootArmed::ControlSubTask` (62cce0) | Untagged. The call's `this` load is at line 0, which r15c gives two merged calls and not one; the three range tests are on consecutive lines and the line of sight four lines on, so it's 3+1, the tagged split. Closed. |
| #2164 | `CPointLights::GenerateLightsAffectingObject` (6ffbb0) | Untagged. The one `vdiv` is at line 0 between the two tests, which r15c gives a division hoisted out of both arms, not one of its own. Closed. |
| #2239 | `CCam::Process_Cam_TwoPlayer_InCarAndShooting` (519810) | Narrowed. The DWARF declares RotateCam at the top (8074, before p2ndPad); `float RotateCam;` there with the zero kept ahead of the clamps matches. The zero's place stays tagged (no row). |
| #2246 | `CCamera::TryToStartNewCamMode` (51e560) | Stays. One test line, its return, a blank, then SetCamPositionForFixedMode: Android's `||`, not two ifs. |
| #2244 | `CEntity::IsEntityOccluded` (71fae0) | Stays. All six corners have their three inlined calls at N / N+2 / N+3: all `||` chains, no three arms. |
| #2238 | `CVehicleModelInfo::CreateInstance` (4c9680) | Stays. One test line and one GetFrameFromId, then the NULL test; that shape is 9 bytes (slots). |
| #2356 | `CPlayerPed::ProcessAnimGroups` (6098f0) | Stays. motionGroup is declared in the else block (2246), and the sum is on the next line, no second test. |
| #2269 | `CWeapon::FireSniper` (73aac0) | Stays. The scale is the line after Normalise (2430); ten rowless lines follow before AddBullet, where a flag test would fit. |
| #2149 | `CCarCtrl::TestCollisionBetween2MovingRects` (425b30) | Stays. Our three and his three half-sizes are on consecutive lines: no `ReturnVal = 1.0f;` between them. |
| #2145 | `CTaskSimpleUseGun::ProcessPed` (62a380) | Stays. The flag is declared two lines above its own `if`, so not `= <condition>`; the start value doesn't show. |
| #2303 | `CPed::PositionPedOutOfCollision` (5e0820) | Stays. The distance test is at the car block's first indent: no nested folded test. |
| #2163 | `CPed::ProcessEntityCollision` (5e2530) | Stays. One inlined Magnitude2D, its register reused at 3877; fits both forms. |
| #2237 | `CTaskComplexSmartFleePoint::ControlSubTask` (65c1e0) | Stays. The lines fit the two assignments exactly, but the function has spare lines elsewhere. |
| #2331 | `CRadar::DrawEntityBlip` (587000) | Stays. Two statements as ours; the columns lean against the bracket only under `if(` spacing. |
| #2113 | `CMenuManager::ProcessFileActions` (578d60) | Stays. A braced fid arm; the line-0 `mov r10, #1` is a phi constant either way. |
| #2151, #2206, #2165, #2038, #2264, #2012 | extra locals or types | Stay. The DWARF has none of the extra locals (and `int32 triId`); #2165's loop body is two consecutive lines, Android's. |
| #2182, #2216, #2251, #2116 | | Stay. No row or local separates the forms (the stores fold, the getters CSE). |

**Learned.** A line-0 row on an ordinary instruction is two copies clang merged from different lines; one copy keeps its
line (docs/symptoms/2026-11-14-0243-*). That answers the "two copies merged by cl's cross-jumper" tags directly when the
mobile build merged them too. Most other tags in this set are counts (frame slots, C2 numbers, priorities) that the DWARF
can only rule a candidate out for.

**Android differs.** In #2217 and #2164 the original's text has the two copies, where Android's has one; Android's build
matches either way.

**Next.** The remaining "copy in both arms" tags (#2237 aside) are worth the line-0 test. #2269's rowless lines 2431-2440
are where FireSniper's flag test sits.
