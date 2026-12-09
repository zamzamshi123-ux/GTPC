# 2026-11-30: #3751 (fpc) a seventh and an eighth precompiled header for package B's precompiled rows, plus Stats and taskallocator

**Asked (maintainer, #3751):** take fpa's lead (a unit parsing a header itself instead of through precompiled.h, #4420)
to package B's precompiled rows (Camera, Heli, PostEffects, ColStore, Entity, Frontend, AEUserRadioTrackManager,
specialfx, replay), then package B's unattempted objects and Stats' NumMenusInUse, backed forms first, else the
smallest tagged one, for LINK 7 linking from sources alone (#4308).

**Done:** 16 copies in place in 11 objects, same bytes and `.bss`:

| object | form | copies out |
|-|-|-|
| Camera | **seventh header** `precompiled_mfirst.h` (short's without Renderer.h, math.h/Draw.h/Maths.h/Vector.h/ColStore.h first); Renderer.h after PedIntelligence.h, CutsceneMgr.h after PostEffects.h; World.h and Entity.h ahead of Camera.h (FAKEMATCH #4424) | 8 → 1 |
| ColStore | seventh header, no change to the unit | 1 → 0 |
| Entity | **eighth header** `precompiled_vtimer.h` (short's without FileMgr.h, Renderer.h, specialfx.h, ColStore.h; Timer.h right after Vector.h), no change to the unit | 2 → 1 |
| Frontend | eighth header; Renderer.h after EmptyFrontendFunction2 | 2 → 1 |
| PostEffects | eighth header; specialfx.h after TimeCycle.h | 1 → 0 |
| AEUserRadioTrackManager | eighth header; FileMgr.h after SetScanState (its own `#undef GetCurrentDirectory` then does, so the file's is gone) | 1 → 0 |
| Heli | sixth header (SHORT_PCH_UNITS), no change to the unit | 1 → 0 |
| replay | sixth header; entryexits.h after AnimBlendAssociation.h | 4 → 3 |
| Stats | Physical.h and menusystem.h ahead of PlayerPed.h (fpb's find), paid by a 42nd eStatsCountPayment enumerator (FAKEMATCH #4425, approval (3)) | 1 → 0 |
| taskallocator | PedGroup.h ahead of taskallocator.h (FAKEMATCH #4426) | 2 → 1 |

The include lines for headers a unit now parses itself are untagged, fitted to the copy runs as fpa's are (#4420).

## Measured

On main 484baca04 + #4422 (47850555b) against this branch on it, cpo9's kit (seq2, `build.py --link-only --link7`,
bssdump), each unit first scored alone (fpb's u2.py) with an experiment hook for a unit's header, then the whole game:

| | main | this branch |
|-|-|-|
| build | `matches` | `matches` |
| seq2 copies out of order | 113 in 33 objects | **97** in 28 objects (16 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image, bytes differ (compact exe) | 7,632 | **6,495** (-1,137) |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2`: all 19 count-fragile functions match at 0. Stats 55a780 is now -0..+1 (was -2..+0:
its payment's extra enumerator moved it up one); the tight ones otherwise as on main: 4e6f60 -2..+0, 52fe10 -1..+2,
5f8180 -2..+1, the rest -2..+2 (Camera's four included).

## Learned

- **fpb's "earlier than the original" rows are fpa's kind.** Frontend's SetLodDistanceScale, PostEffects'
  TriggerCameraFlash and AEUserRadioTrackManager's GetCurrentDirectory are a `.pch` record coming out ahead of the
  unit's records that the original has before it; once the unit parses the header itself, its include line places it,
  even after the file's first function (AEUserRadioTrackManager's FileMgr.h after SetScanState, as Frontend's
  GenericGameStorage.h already is after EmptyFrontendFunction2).
- **Some want a `.pch` order, not the unit.** Camera's run starts with math.h's `_modff`/`_tanf`, CDraw's four, CMaths'
  Tan/ASin and CVector's `!=` before Camera.h's first inline: those are `.pch` records, so they need math.h, Draw.h,
  Maths.h and Vector.h at the head of the `.pch` and more unit IL ahead of Camera.h (World.h and Entity.h, tagged).
  Entity's CTimer copy wants Timer.h's records between `ex` 0x3a0b (Camera.h's frustum getters) and 0x48df
  (CBaseModelInfo's): Timer.h after Vector.h gives 0x46cf; after matrix.h 0x5392, first 0xa8a. ColStore's GetSize wants
  ColStore.h ahead of Timer.h; parsed by the unit (ColStore.h after Streaming.h) it's in place too, but CColStore's
  statics reorder in `.bss`. So two headers: Entity's Timer.h place and ColStore's can't share one.
- **Camera.cpp's count-fragile functions read the `.pch` order.** Under the eighth header's order (or the seventh's
  without FileMgr.h, or with Timer.h moved) Process_DW_HeliChaseCam/CamManCam differ: the seventh keeps short's order
  after the first five.
- **Not landed:** specialfx's C3dMarker pair (its explicit inline ctor/dtor in specialfx.h are records at the header;
  the original's sit with the implicit ctors of the arrays: a header question), replay's AnimBlendAssocGroup/AnimManager
  three (they want `.pch` offsets past 0x16360, the unit's clothes records: no list puts them there), Entity's
  CRect::Add, Frontend's CMousePointerStateHelper(), Camera's ~CVehicleCamTweak (Camera.h's own order).
  CustomBuildingDNPipeline: CustomCarEnvMapPipeline.h parsed by the unit sends 9 own functions out. carai: every
  header but the tlate one costs UpdateCarAI (41da30) its bytes. MemoryMgr, Radar, pathfind, Building, AnimManager: no
  header list changes their rows (u2 under the six candidates); pathfind's CPathNode accessors and AnimManager's
  AnimBlendAssociation.h records want a header order or unit IL nobody has found.

## Gates

On the final tree (main 71c43285a + this branch), each run on its own: build.py `matches`; build/gta_sa.exe and
build/gta_sa_original.exe start 23343eaae1b8ec10, build/gta_sa_normal.exe equals config/gta_sa_normal.sha256;
`try-func.py --all` 0 failed; `build.py --nonmatching --link-only` built; check-relocation.py 0 bytes differ with no
pointer to explain them; `link7.py --nonmatching --check` exit 0; `gen-ide.py --check` and `check-build-tools.py`
exit 0.

Kit: `~/.cache/gtasa-maintainer/fpc/` (fpa's and fpb's, plus recs.py: a unit's `ex` and `.pch` records merged by offset
for its seq2 names; grid.sh: u2 and own bytes for units under header variants; mkh.py; bss1.py).
