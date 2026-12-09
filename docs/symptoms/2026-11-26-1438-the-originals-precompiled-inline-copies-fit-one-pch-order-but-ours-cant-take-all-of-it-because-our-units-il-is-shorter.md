# The original's precompiled-inline copies fit one .pch order, but ours can't take all of it because our units' IL is shorter

Family: tools

**Symptom:** a unit's copies of precompiled inlines (P copies) come out in a different order from the original's, though
our build emits them in our `.pch` order. Copies of precompiled inlines are merged in by `.pch` offset
([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)),
so the original's P copies, across all units, should fit one precompiled.h order. They don't fit ours. pco counted 56
units with at least two P copies, 346 P copies in all, of which 55 were out of the original's order on main 5690cfb6b.
Our build emits them in our `.pch` order (0 inverted pairs), except for held copies (templates, Streaming's Remove*
functions and `CVector::Magnitude`, which come mid-unit in both builds).

**Try:** fit the header order to the copies, then move only what costs nothing.

- **Count only in-run copies.** Use only the P copies that LINK takes from a unit and whose original address lies inside
  its run ([the include-order caveat](2026-11-26-1438-a-units-header-inline-copies-inside-its-own-run-give-the-originals-include-order-and-androids-include-lists-dont.md)).
- **The fit** (pco's fit.py, include edges hard, ties broken towards ours) violates 124 of 867 cross-header pairs, where
  ours violates 303: Clock, Maths, Vector, color, Vector2D, Rect, matrix, Timer, Draw, (Pool), AnimBlendAssocGroup,
  CompressedFloat, Quaternion, AnimBlendSequence, AnimBlendHierarchy, AnimManager, FileMgr, Streaming, Renderer,
  CutsceneMgr, TxdStore, specialfx, pointlights, the three AE audio headers, weather, PC_PlantsMgr,
  CustomCarEnvMapPipeline, tag, entryexits, shopping, ColStore, stuntjump, sprite2d, loadingscreen. The strongest pairs
  against ours are Maths, Vector and matrix ahead of Timer (carai's 41bce0 on, carctrl, cheat, record and Physical, with
  none against), Clock ahead of Timer (AERadioTrackManager 4e7ee0/4e7ef0 against 4e7f40), and AnimManager, FileMgr and
  Streaming in that order (streaming 406f90, 407040, 407070).
- **Conflicts the fit can't settle:** Draw against Maths and Vector (Camera has Draw's copies 509700-509730 ahead of
  Tan/ASin at 509740/509750, and carctrl has the maths and Timer ahead of Draw's 420bc0/420bd0). Rect.h comes first in
  IplStore's run (404190-4042d0, ahead of Min, CVector and CVector2D), though Rect.h includes Vector2D.h. That suggests
  Rect.h and Vector2D.h weren't precompiled in the original at all (a lead). Also AnimBlendSequence against Quaternion,
  and weather's IsFoggy against `CAEWeatherAudioEntity()`.
- **Why the whole fit costs us.** pco's trial T1 with the fitted order gave link7 148, own plus copies 1263 against 1153,
  and P copies 31. AEPoliceScanner's PlayLoadedDialogue then differs by 8 bytes at 4e7158, and World, player,
  TaskGangs, TaskBasic and TaskCar get held. Timer second gives 124, and matrix first 87. Our units are shorter in IL
  than the original's, so an inline late in the original's `.pch` lies past our units' IL offsets where it didn't lie
  past the original's, and our callers wait (pch5's finding again). Copy order and our function order can't both be
  met yet.
- **What landed** (#4193): three moves that cost nothing, each with the copies cited in a comment. color.h comes right
  after matrix.h (main's precompiled.h:24; script's CRGBA copies 463360/463370 are ahead of EnableStreaming's 463520),
  Renderer.h ahead of CutsceneMgr.h (:28-29; Camera 5099b0/5099f0, streaming 407360-407380 ahead of 407390), and
  shopping.h after entryexits.h (:36-37; script 463700 ahead of 463710). P copies went from 55 to 51 of 346, and own plus
  copies from 1153 to 1148 (font 6 to 2). link7 stayed at 42, and cwprobe's rooms were unchanged: a header move adds no
  symbols. "Right after matrix.h" is one placement the evidence allows (aud83). script's run fixes Vector.h (463340)
  ahead of color.h, ahead of Timer.h (4633b0), ahead of Streaming.h, and nothing places color.h against Draw.h, FileMgr.h,
  matrix.h's own inlines or TxdStore.h.
- **Inside a header** (phi, #4197): libGTASA's DWARF and the copies agree on three member orders, and an in-class swap
  gives each for free. GetTimeScale comes ahead of SetTimeScale (main's Timer.h:59-60; cheat's copies 4383e0, 4383f0),
  IsLoadingPriority ahead of SetIsLoadingPriority (main's Renderer.h:46-47; streaming 407360, 407370, libGTASA's renderer.h:112
  and :113), and SetEnvMapLightingMult ahead of GetEnvMapLightingMult (main's CustomCarEnvMapPipeline.h:147-148; CarFXRenderer
  5d5aa0, 5d5ab0). P copies went from 51 to 48 of 343, and link7 stayed at 42. libGTASA's own form defines SetTimeScale
  and SetEnvMapLightingMult after the class (libGTASA's Timer.h:115 and libGTASA's CustomCarEnvMapPipeline.h:238). An out-of-class
  `inline` definition in a precompiled header adds symbols, so either one breaks PedGroup's 5f8180 by 9 bytes. Put
  GetTimeStep after GetTimeScale (libGTASA's :90 against GetTimeElapsedInMilliseconds' :83, carai's copies 41bd30 then
  41bd50) and #3750 goes from 42 to 58, with holds in 9 units: GetTimeElapsedInMilliseconds calls GetTimeStep, and an
  inline calling one whose body comes later in the `.pch` holds its callers (ord6, #4082).
- **LINK's `.text` bytes in place can fall for a right move.** #4197 cost 10 bytes in place (aud85). In CarFXRenderer the
  original has GetDirtMaterial first (5d5a90), then the setter, then the getter. Ours still holds GetDirtMaterial behind
  the accessors, and before #4197 the 10-byte setter sat at its own address only because the getter and GetDirtMaterial
  are both 16 bytes.
- **Two `.pch` waits stay for other reasons.** Timer::UpdateVariables waits on `CMaths::Min` through
  `SetTimeStep(CMaths::Min(...))`, because Maths.h comes after Timer.h in our `.pch`, so no Timer.h order frees it
  (phi). font's PrintChar and loadingscreen's RenderSplash are freed only with Rect.h, Vector2D.h and color.h moved up
  together, which changes AEPoliceScanner's 4e7158 and holds AESoundManager: that needs a backed payment.

**Checking a precompiled.h reorder** (aud83): build a lowercase symlink farm for deps/vc7's INCLUDE and PLATFORMSDK
(`fm/aud83/inc`, `fm/aud83/cl.sh`). Compare each header's chunk of clang `-E` output across the two orders (chunks.py),
which proves no conditional depends on the order, and compile each moved header alone with
`-fno-delayed-template-parsing`, which proves it needs nothing from a later header.

Kits: `fm/pco/kit` (pchlist.sh, collect.py, porder.py, runview.py, hseq.py, fit.py, inhdr.py, score.py, trial.sh),
`fm/phi/kit`. pchlist.sh needs build/modern/headers.yaml, which a fresh worktree lacks (aud85).

**Measured again on 40e36f73d: our merge has no second rule, and the original's copies agree pair by pair but fit no
single `.pch` with our IL** (mrg, #3750 [7259413972](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7259413972);
zsrv's scratch `fm/mrg/kit`, `pchres.py`, `pchcons.py`, `permsim.py`, `blocksim.py`, `blocksearch.py`):

- **Ours is fully explained.** Of the 156 rows where the original disagrees with ours, 68 are precompiled bodies, and
  pred3's sim3 places 67 of those exactly where our objects have them: own bodies at their IL offsets, `.pch` bodies at
  their `.pch` offsets, the P/F/S holds. Ties, a pass split or first-reference emission would show up as `.pch` rows
  sim3 gets wrong against ours, and there's 1.
- **The original's copies are consistent.** Its runs in the `/Yu` units, held bodies left out, give 643 ordered pairs
  of precompiled copies: 0 contradict each other across units, 109 contradict our `.pch` order. By class: CMaths,
  CMatrix and CVector ahead of CTimer (26); CStreamingInfo ahead of CRenderer/CCutsceneMgr (32, streaming); CMaths,
  CVector and CAnimManager ahead of CFileMgr (16); CEntryExit/CRect ahead of CVector2D (9); CClock ahead of CTimer;
  CColStore ahead of CStreaming; CAnimBlendAssocGroup ahead of CQuaternion; GetTimeElapsedInMilliseconds ahead of
  GetTimeStep inside Timer.h (carai).
- **No one `.pch` order fits with our own IL** (sim3 tree-wide, base 278 against the original, own 32 predicted):

  | change to our `.pch` order | against the original | own |
  |-|-|-|
  | each violating body lowered below its successor | 516 | 277 |
  | each successor raised instead (a topological order gives the same) | 302 | 66 |
  | Timer.h's and Clock.h's bodies after matrix.h | 283 (carai -2, cheat -1, record -1; Radar, Frontend_PC, AERadioTrackManager, mblur, Game, gamelogic worse) | |
  | Maths/Vector/Matrix at the start (hld5's CVector()/CMatrix() ≤ 0x18 bound) | 751 | 462 |
  | single-class block moves, 70 units (partial) | best CRect at 4612: 257, but 238 → 270 against ours | |

  carai, cheat and record want matrix.h's bodies below Timer.h's, while the P holds on CVector/CMatrix that dozens of
  units share with the original (Camera, Vehicle, Ped, AEVehicle) need them high.

So the `.pch`-to-`.pch` order is one order, and the `.pch`-to-own placement isn't. The likely reading is the one of
[the per-unit `.pch` file](2026-11-29-0217-copies-held-in-the-original-by-no-text-of-their-unit-say-the-originals-precompiled-header-held-other-bodies-for-those-units-and-no-single-list-change-reproduces-it.md):
the original's units didn't all compile against the same precompiled content (as the accepted empty `.pch` already
is for 16 units), or their own IL was larger ahead of those bodies. TaskGoTo's CPathNode::GetCoors (667310) is the same
evidence: it inlines the precompiled `CVector(MMM)` (`.pch` 13405), and the original has it between Vector2D's
`operator=` (`.pch` 39928) and Ped.h's GetDesireadHeading (own 72681), so its own key had to sit inside TaskBasic.h →
Ped.h's chain; Android's include order gives a key below 13405, where it waits. No small form exists (a header ahead
of TaskBasic.h for room puts own +44), so it waits on the `.pch` decision (#3751). tail's
header-order scan (zsrv's scratch `fm/tail/kit/hdrscan.py`, each `.pch` header in libGTASA's definition order,
tree-wide) agrees: only Vector.h's and AnimBlendHierarchy.h's orders gain, and libGTASA's own Timer.h order is +16
worse.
