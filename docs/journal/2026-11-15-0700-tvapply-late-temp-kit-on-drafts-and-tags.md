# 2026-11-15: #2579's late-temp kit applied to the tv-gap drafts and FAKEMATCH tags (tvapply)

**Done.** Ran `ida/tvorigin/kit` (tvhook install, lc.sh, tvlog.py) on PrintMap (575130), CreateRoadsignAtomicA
(6feda0), CAESoundManager::Service (#2340), CCollision::ProcessColModels (#2344/#2443),
CPathFind::GeneratePedCreationCoors (#1766's TestDistSqr) and CPlane::PreRender (#2371), with serial variant runs
(logging compile for the tvs, try-func for the bytes). No natural form matched, so every tag stays; notes only.
FlyingControl (6d85f0) was left: its order is a hash wrap of split members, not a late temp, and it is 85 masked
instructions off for other reasons.

**Learned.**
- Where a late temp is made decides what can move it. 6feda0's tv1094/tv1098 come from the vertex loop's block VN, the
  455th of 1027, after the whole function's VN walk, so a node anywhere in the function counts. They need +50, or
  one more early pool plus 18. Bracketed scale statements give +46, but the brackets stop the copies folding.
- Two temps made by the same loop's optimiser stay a fixed distance apart (#2340: unroller IV expr and strength
  reduction, always 81). Only the first one's number mod 4 matters there, and anything in the function walk moves it.
- Commute lines also print early temps as `tvN` (pathfind's tv218/tv223 sit below the late pool at tv608). tvhook
  doesn't log those; #2513's pool rule does. tv223 is the last number of its pool, so one more early temp between the
  two pushes it 33 up.
- PrintMap's two conditions combine to 2d + k in {24, 25, 26} (d late temps fewer, k c1 symbols more ahead of the
  loop, k <= 16 slack). The only byte-neutral removals are the two redundant `(MAP_OFFSET_ - 140.0f)` brackets (d = 2).
- ProcessColModels with Android's text: P = 3357, X = 2395, T = 3830 (conditions in the unit's comment). Android's
  dead locals, nested test and `> 598` caps move nothing; pPlanesB moves T by +4.
- Android's forms in Service are all byte-changing except the direct m_SoundReference reads (-1).
- CPlane::PreRender's line-table forms (fAngle on its own line ×3, constant-first propeller) are 2285 bytes off at
  0-20 unused ints. The frame moves first ([esp+18h] for 10h), so they are a frame-packing problem.

**Next.** 6feda0 needs a byte-neutral source of ~50 nodes anywhere, or a pool plus 18. #2340 needs net +2 (mod 4)
late temps from a PC-specific form. PreRender's fAngle splits need the frame model.
