# 2026-11-30: a tenth precompiled header for streaming.cpp, in its copy run's order (#4475)

**Done:** streaming.obj had 36 of the 76 copies out of order, nearly all in its head run (406c90-407410): the
precompiled copies (math.h's, CMaths', CVector's, CTimer's, CFileMgr's, CAnimManager's, Streaming.h's CStreamingInfo
ones, CRenderer's, CCutsceneMgr's) came out in precompiled.h's order, ahead of or after the copies of the headers
streaming.cpp parses itself, and the stub at 406cd0 sat after the CBaseModelInfo copies. A precompiled inline's copy
comes out where the unit's own IL passes the inline's offset in the `.pch`
(docs/symptoms/2026-11-25-1428-*), so the order of the precompiled headers, and the IL of the ones with no copy in
the run between them, decide where each precompiled copy falls among the unit's.

- `src/Game/precompiled_streaming.h`, a tenth precompiled header, used by streaming.cpp alone
  (build.STREAMING_PCH_UNITS, standing approval (2)): precompiled.h's 23 headers, with math.h, Maths.h and Vector.h
  (which precompiled.h reads through matrix.h) named on their own, in this order: weather.h, Clock.h,
  CustomCarEnvMapPipeline.h, math.h, Draw.h, Maths.h, Vector.h, Timer.h, matrix.h, color.h, Quaternion.h, TxdStore.h,
  AnimManager.h, FileMgr.h, specialfx.h, pointlights.h, Streaming.h, PC_PlantsMgr.h, tag.h, entryexits.h, Renderer.h,
  CutsceneMgr.h, shopping.h, ColStore.h, stuntjump.h, loadingscreen.h. No header is added or dropped, and Streaming.h
  stays precompiled, which streaming.cpp's `.bss` needs (pch2, #3258).
- The stub at 406cd0 is at the head of the unit, ahead of ColModel.h's line (aud137's t1, #3750 7246303836), and named
  by the naming rule: `EmptyStreamingFunction0`, "real name unknown ... (was nullsub_212)" (config/matched's symbol
  with it). Same bytes.
- tools/gen-ide.py has the tenth header's through name and unit; ide/ regenerated.

The order is a search's, not a known original list: one-unit compiles of streaming.cpp (scratch u2.py, scored as seq2
scores the object) under GTASA_PCH_FILE, hill-climbing from precompiled.h's order with the maths headers after
Clock.h and Timer.h after Vector.h (as precompiled_vtimer.h has them): a full round of every single-header move
(25 -> 17, Streaming.h ahead of PC_PlantsMgr.h), then rounds moving the headers with no copy in the run to the
key headers' edges (17 -> 14 -> 13, weather.h and CustomCarEnvMapPipeline.h first). A round moving each header with
copies to every place, and one moving every header to every place, find nothing below 13.

Measured on main 490fbd325:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2) | 72 in 18 objects | **49** in 18 (streaming 36 -> 13) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 5,651 bytes differ | **5,194** (-457) |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes (streaming's 4087e0 matches at every shift).

**Left in streaming.obj (13):**
- math.h's fabsf, floorf, sqrtf (406c90-406cc0) and CBoundingBox::GetBoundRadius (406d40) come after the stub. The
  original has math.h's three ahead of it, so its unit had more IL of its own ahead of the stub than the `.pch`'s
  reserve and those three bodies; no include line moved ahead of the stub gives that without copies of its own
  (each of the unit's 62 include lines tried there: 13 at best).
- CPopulation's GetPedGroupPed and GetNumPedsInGroup: population.h's own order (lc1, #4553: in the class they cost
  4 symbols in every reader).
- CAnimManager::GetAnimationBlock (406f90) after CEntity's first five, RequestAnimations (407120) after
  EmptyStreamingFunction1, CTheZones::GetLevelPlayerIsIn (407150) early (PopCycle.h includes zones.h), CRenderer's three
  and CCutsceneMgr's (407360-407390) after ClumpModelInfo.h's instead of after EmptyStreamingFunction3: each wants
  its `.pch` offset between two of the unit's that no order of these headers gives at once (RequestAnimations and the
  stub around it are a few bytes of IL apart; Renderer.h would need more IL after Streaming.h than the other headers
  hold). zones.h in the header (after Streaming.h or anywhere) changes nothing.
