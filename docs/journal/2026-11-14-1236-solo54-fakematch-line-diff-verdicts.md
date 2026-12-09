# 2026-11-14: solo54, what the line-diff pass came to for each FAKEMATCH tag

The scan and its ranking are in 2026-11-14-1227-solo54-fakematch-line-diff-pass.md: 124 tagged matched functions,
110 compared, 102 with a live tag. These are the verdicts, by what the rows show. A tag said to be "read before" was
already read against the DWARF on its issue (solo9, solo12, solo13, solo16, solo18, solo36, solo43), and the scan
agrees with those readings.

**Tags removed** (#2464): RestorePlayerStuffDuringResurrection (442060) and CTrailer::ProcessAI (6cf590), both #2396.

**The rows give Android's text, so the tag is a real workaround** (all stay):
- 6f4040 CDoor::Process (#2396): 163 is `m_fAngle += m_fAngVel;`. Every form with it is 204-208 bytes off.
- 4e50e0 RequestPedConversation (#2335, commented): one row on 912. Our `PedSpeech1` reference adds a second.
- 6ddf60 AddWaterSplashParticles (#1163, commented): the `for`'s header has two rows, which is Android's
  `j <= splashCount`. 6619's columns (33, 48~) are 10 characters further on than either text's.
- 5f5d80 ComputeClearTarget (#2387, commented): 2114 is `wInitial *= ms_fPedNominalRadius;` (Vector.h's
  operator*=, solo53's). Our iMaxCountLoops has the original's columns, and Android's doesn't.
- 628350 AimGun (#2397): 8684's Cos call at 27 and the `+=` on 8686 are Android's one statement, wrapped.
- 5f3880/5f3970 (#454), 6d0e90 (#1162), 73c1f0 (#1164), 535fa0 (#2099, pGeom on 1047/1048), 6a9d70 (#1640, orien
  initialised on 6811), 66ebe0 (#2264), 5e2530 (#2437), 5f3dd0 (#2151), 7241c0 (#2206), 4c4f70 (#628): read before.
  4c4f70 also has Android's `if (RpSkinGetVertexBoneWeights(pSkin))` on 274, and our `(RwMatrixWeights *)` cast is the
  original's: 277's call is at our column (one character off at the same depth), about 20 characters past where Android's
  cast-less text puts it.
- 5da230 SetFxEnvTexture (#1691, commented): the `== true` isn't the original's (812's columns are Android's plain
  test's), but the arm order is: the GetFXMatEnvTexture arm's lines follow the `if`, so `if (!fxTexture)` is right.

**PC's code differs from mobile's there, so the rows don't apply:** 602590 CInterestingEvents::Add (#2387,
commented: mobile subtracts the camera's plane distance, PC adds a negated one; the mobile form is 113 bytes off, PC's
form with GetPosition() straight in 7 or 23); 57d8d0 DrawContollerScreenExtraText (#2387, PC-only combo text);
57fd70 UserInput (#811, LIB_KeyboardIsDown on mobile); 64ef00 IsCarQuickJackPossible (#1038: the rows stop at
CanPedOpenLocks, 1104).

**No row either way** (counts, brackets, dead stores, register and frame workarounds, or a constant): 422620 and 42f3c0
(#1328), 423000 (#2429), 424210 (#2129, the second store has no row), 425b30 (#2149, the 1.0f has no row), 427740
(#2104), 44e790, 56a490, 56ba00, 590280, 6dbce0, 6de880, 51cc30, 50f3f0, 58c250, 5b2330, 73b550 (#1766), 465e60
(#1118, case 89 isn't paired), 47fa30 (#1273), 48b590 (#2351), 4a2c40 (#2387), 4be7d0 (#1233), 4c9680 (#2238), 4ea010
(#2433, needs Maths.h's #2426), 4fee20 (#2302), 501960 and 501650 (#2329), 519810 (#2239), 521500 (#2216), 548680
(#2116), 578d60 (#2113), 59d7f0 (#2012), 5d0f50 (#775), 5d5bc0 (#614), 5d8cd0 (#2390), 5db310 (#878), 5ddeb0 (#492),
5e0820 (#2303), 5f1b00 (#1684), 60ea90 (#1208), 62a380 (#2145), 6419f0 (#983), 65c1e0 (#2237), 691320 and 638d30
(#1751), 6a65d0 and 73cdc0 (#2011, Vector.h), 6a7650 (#1689), 6a8580 (#1075), 6ae0d0 (#2251), 6c94a0 (#2371),
6daf00 and 6dd130 (#1691), 6e0e20 (#2165, no `alpha` in the DWARF), 6f1180 (#877), 715f40 (#798, the copy back has no
rows), 71afc0 (#1270), 71fae0 (#2244), 7229c0 (#2038), 73aac0 (#2269), 4f0000 (#2340), 5435c0 (#1153), 602c00
(#1067), 4185c0 (#2344, #2443), 5a6040 (#795), 516b20 (#1855), 6098f0 (#2356), 51e560 (#2246), 6f7900 (#2101),
707b40 (#831). The high hunk counts of the last few are lines the pairing couldn't place (mobile-only or merged code),
not text.

**Leads, not followed up:**
- 4abac0 ComputeEventSourceType (#1751): the source test is on two lines, 14 (`if(pEntityCreatedEvent`) and 18 (the
  type compare at :10), and the three tests are at two tabs. So they're one `if` across lines, not nested ifs: the
  nested form gives 24 one tab deeper. Our one-line `&&` is that shape, and the `else` store still has no row.
- 554b10 ScanBigBuildingList (#1766): 2166 and 2167 each have two rows, at 25 and 57, where `(BlockX - 15) * 200.0f +
  100.0f` gives four. In ScanWorld, each LOD frustum line (1362-1371) has a single column. So the sector arithmetic is a
  macro, whose own brackets would explain the tagged ones. Its name isn't known.
- 6144b0 PickRiotRoadBlockCar (#1082, commented): no list local in the DWARF, and the test is one row at 84 on a
  two-tab line, an `&&`/`||` chain on the inlined GetVehicleList. The index test is still unexplained.

**Left alone:** 48a320 (#2448) and 453690 (#2181), which zsrv's PR #2460 has; 6b9250 CBike::ProcessControl (#2345,
solo53's); the pads; Camera.cpp's 518500, 51a740 and 51b120.

**Found:** two tags name issues that are closed: 59a030 Shop_PlaceFixedUnits (`FAKEMATCH (#544)`, closed after
#1866 left this call site alone) and 61d0b0 FightHitCar (`FAKEMATCH (#2055)`, closed after fml6's log). Both
workarounds are still in the source.
