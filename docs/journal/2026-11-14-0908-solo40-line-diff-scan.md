# 2026-11-14: solo40, line-diff.py over every game draft and every FAKEMATCH-tagged function

**Done**
- Wrote tools/line-diff.py (its own pull request) and ran it as
  `python3 tools/line-diff.py --drafts --fakematch -j 8 --json OUT`. One function is `python3 tools/line-diff.py
  ADDRESS [-v]`. `--text FILE` tries another text of the function, and `--prelude FILE` declares names Android's file
  lacks. The tool compiles our text of the function with Android's r15c clang, in place of Android's definition in
  Android's file, and diffs its rows against libGTASA's. It pairs lines by the code, because Android's line numbers
  aren't the original's (symptom 2026-11-14-0908).
- Checked it on known cases:
  - Matched functions come out at instruction similarity 1.000, for our text and for Android's.
  - The pre-#2425 RequestGeometry (5a41c0) gets "-11 characters before the code" at line 161, which is `uint32
    fullKey = ` against `key = `. The fixed text doesn't.
  - UpdateVariables (5618d0) shows the original's two-line CMaths::Min.
- 220 functions were scanned: the game drafts (C sources left out) and the matched game functions whose body or comment
  carries a FAKEMATCH tag. 124 compared. The rest:
  - 70 don't compile in Android's file. They use names Android's file lacks or types it spells another way:
    `unk_*` globals (AEPedAudioEntity, WaterLevel, Transmission), HUD_X/HUD_Y and CMenuManager fields (hud, Radar,
    Frontend), GxtChar against char (pickups, TaskGangs, font), RADTODEG/DEGTORAD (scripts), D3D9 types
    (CustomCarEnvMapPipeline), CPad and CCamera members PC has and Android doesn't (Camera, TaskAttack, Vehicle), and
    CReplay (cover, ProjectileInfo). `--prelude` is there for fixing one by hand.
  - 23 have no definition in Android: replay.cpp, AEBankLoader, AEWMADecoder, AudioFileQT, the sub_* helpers and
    IsEnvirinmentMappingSupprted.
  - 2 have no symbol for Android's definition, and 1 (CPlayerPedData::operator=) wasn't found in our file.
- Hunks of ours alone (not in Android's text too), in the 124: 250 col, 177 orig, 155 shift, 149 ours, 42 hdr, 26
  moved, 21 merge, 18 split, 4 stmt. There were also 65 of layout only (43 kw, 22 wrap).

**Leads, per function** (I measured none with cl 13, and changed no code)
- 4619c0 CRoadBlocks::CreateRoadBlockBetween2Points: the original stores TowardPlayerUnit.x (607) before .y (608),
  Android's order, with the same columns as ours. The draft's y-first order is cl tuning for the DotProduct's operand
  order, not the original's text, and its comment now says so.
- 5618d0 CTimer::UpdateVariables, which solo38 has: on 370 the original has seven characters fewer ahead of the divide
  than ours, the length of `(float)`. So its `float millisecondsElapsed = ...` probably has no cast. I passed this on and
  didn't touch Timer.cpp.
- 71e5d0 COccluder::ProcessOneOccluder: the twelve face tests have the original's columns [7 56], which fit Android's
  `bFaceFacingCamera[a] != bFaceFacingCamera[b] && ...`. Ours, `(a ^ b)`, adds columns. The draft says `!=` was tried
  with cl.
- 5ea220 CPedAttractorManager::IsApproachable: fDist's line has one column (44), so the original used an inline
  DotProduct, not a written-out sum. The draft lists that combination as tried.
- 66ebe0 CTaskComplexFollowNodeRoute::CalcGoToTaskType (FAKEMATCH #2264): `int index = m_iProgress;` is on 2238 and
  the GetSize() test reads m_pPointRoute on 2239. There's no reference local in the original, which agrees with the tag.
- 5f3880 LiesInsideBoundingBox and 5f3970 IsEntityBlockingTarget (FAKEMATCH #454): there are no columns on the sum's
  line, so the original used the inline. This agrees with the tags.
- 627600 CTaskSimpleGangDriveBy::LookForTarget: the angle wraps are one-line ifs (8187: `if(...) ... -= TWOPI;`), as
  gcols found. That is layout only.
- 73c1f0 CWeapon::TakePhotograph: the split and merge hunks are clang's store scheduling, not a text difference.
- 7229c0 CCheckpoints::Update: the only extra line is PC's `printf("Done")`, which the mobile build doesn't have.
- I haven't read the other 26 `moved` hunks yet. 13 are in CCarCtrl::GenerateOneRandomCar (430050, similarity 0.954
  against Android's 1.000, so maybe mobile code). The rest are in 6513a0, 68dc60, 714650, 4e50e0, 4a2c40, 5e2530,
  5f3dd0, 6faec0 and 66ebe0's index (above).

**Learned**
- Most `col` hunks with the same number of columns are spacing (`a*b` against `a * b`, `if(` against `if (`), and so
  are many `shift`s. The strong hunks are `moved`, `split`/`merge` that the join pass doesn't explain, a `col` whose
  count differs, and `shift`s the size of a declaration or a cast.
- Android's instruction count matches libGTASA's for every function compared, so the instruction alignment pairs
  lines well. A function whose own Android line is under 1.000 is mobile code there.

**Next**
- Read the unread `moved` hunks.
- Write preludes for the drafts that don't compile, the CPad/CCamera and `unk_*` ones first.
- Measure the occluder's `!=` against the current form with the masked diff.
