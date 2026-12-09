# 2026-11-24: symptoms from the Camera round 2, the gapped keep maps, the RW declaration homes and the getter pool limits (doc47)

**Done:** I wrote up our six PRs merged since doc46's #4097, and one pass that opened no PR:

- merged PRs: cmk2 #4098 (#4061 round 2: six more sites and 12 declaration copies home), dcl3 #4099 (the declaration
  scanner's rows classified, five RenderWare declarations and TexturePool.cpp's `_RwD3DDevice` copy home) and aud51
  #4100 (the audit of #4098: Game.cpp's redundant extern and PedGroup.cpp's include comment);
- merged while I worked, one short finding each: ordz #4101 (#3750: Android includes in AudioEngine.cpp and font.cpp),
  rwm #4103 (the three RW #4061 tags gone) and aud52 #4102 (the audit of #4099: barwtyp.h and matfx.h);
- no PR: tvn (#2730, #2881, #2721 and #2970 against c2t's getter rule; none pays).

Almamu's own passes aren't documented here. The branch started on main ad08c65a1 and merged origin/main 9c6ebbe2c
(#4101 to #4103) before the last three findings. Every line of ours I cite was read on the merged tree. The numbers come
from the passes' result files, kits and issue comments, which I re-read: cmk2's model table, il-dump logs and include
sweep, cmk2's and aud51's cwprobe `--full` maps, cmk2's DWARF-lack lists, dcl3's classification, and tvn's pool comments
on the four issues.

New files (`2026-11-24-2045-`):

- **gapped keep maps (tools):** cmk2 landed ControllerConfig, Stats and carctrl on keeps outside their rooms (+6,
  +14, +10) and EventHandler on the first keep of its upper run (+10). The maps before and after are in the file, and
  a combined move has to be tested against all 64 shifts.
- **declaration homes (tools):** dcl3's order for a scanner row's home (Android's header, then the SDK module's, then
  the definer's), and why a PC-only name in its definer's own header stays. Scanner 61 to 60, and d3d9convrt -31..+17.

New files (`2026-11-24-2113-`):

- **VC6 windows wrap mod 64 (tools):** rwm's pad sweeps at the home header with the move applied, the windows before
  and after, and the payments (Android's includes, a prototype by its first user).
- **DWARF decl_file (tools):** aud52's barwtyp.h and matfx.h. A type's decl_file beats the definer's header, which is
  where #4099 had put `dgGGlobals`.

Extended:

- 11-23-0530 (Android's includes and held functions): ordz's AudioEngine.cpp and font.cpp. An Android include that
  the unit doesn't need can still free a precompiled-inline waiter, at one position only.

- 11-24-1647 (mod 64): round 2 landed, with a pointer to the gaps.
- 11-24-1647 (split): ConvertPedNode2BoneTag's split paid by `bZoomIn` and `bustedDWFOV2` between the keys. Camera.h's
  four externs and Globals.h still need 4 backed symbols, and gHCM leaves 3.
- 11-24-1647 (include): PedGroup's TaskBasic.h after PedGroup.h, with the keeping positions as aud51 measured them.
  EventHandler's only key is its own `"CompPotPedCollResp"` literal after all 54 includes, so only the headers' total
  moves it.
- 11-24-1647 (rooms): the table now has the rooms after #4098 beside the ones after #4095, with the RW rooms after
  #4103 (bamatrix -16..+20, baclump -10..+13, batextur -9..+3, d3d9convrt -31..+22).
- 11-24-1647 (getters): tvn's pool map. A direct read drops a pool only next to a pool's edge (UpdateCarOnRails' early
  class had a deficit of 2), so check `slack.py` first. The locals' peak is made of the inliner's kept by-value
  parameters (FindLinkPointer's `CLinkAddress`, SetMoveSpeed's CVector), and writing an inline out lets C2 share
  addresses, which changes code. FlyingControl, PrintMap and TestSphereTriangle are covered too.
- 11-24-1647 (RW homes): dcl3 took the d3d9rendst.h lead, and rwm removed the three VC6 tags in its table.
  CustomCarEnvMapPipeline.h's tag blamed Stats. The units it breaks are EventHandler and PedGroup, and rwm reworded
  it.
- 11-24-1445 (giving a copy a home): the scanner count after dcl3, with a link to the homes file.
- 11-20-0716 (DWARF statics): a `static const float` emits data and costs 2, where a plain `const float` local costs 1
  and keeps PC's immediate (`bustedDWFOV2`).
- 11-16-2352 (a new block renumbers statics): aud51's read-by-name `bZoomIn` passed try-func, but build.py failed on
  `alphaLimHeliCam`'s `?KJ@` row.
- 11-21-1701 (missing DWARF locals): pair functions by mangled name or merge overloads. ProcessShake's,
  ProcessVectorMoveLinear's and ProcessFOVLerp's `curTime`/`t` were false reports.

Re-pointed: doc46's `repoint3.py` moved 28 cites in the 2026-11-23 and 2026-11-24 files from 50d0dba47 to ad08c65a1.
I fixed three more by hand (script.cpp's sprite rectangles, World.cpp's RemoveEntityInsteadOfProcessingIt,
DamageMgr.cpp's SetAeroplaneCompStatus), and undid one that hit a cite I had written on the new main (PedGroup.cpp's
VisibilityPlugins.h). The files I extended from 11-20 and 11-21 had stale cites too, which I fixed by hand: six in the
DWARF-statics file and six in the missing-locals file. A cite pinned to a named main and libGTASA's row cites were
left as they were.

**Learned:**

- The room round 0 isn't the constraint. The whole 64-shift map is, and three of #4098's units landed outside their
  rooms with no payment.
- Where a key is in the unit's body after every include, no include order helps. That decides between paying by
  include order (PedGroup) and paying by total (EventHandler).
- A same-bytes claim for a restructure needs build.py, not try-func, whenever the function has statics after the new
  block.

**Next:** the leads the passes left: effectPipes.h's six `_rpMatFXPipelines*`/`_rpMatFXSetup*` declarations (a
d3d9/effectPipesD3D9.h, aud52), bamatrix.h's `_rwMatrixSetOptimizations` (+2, rwm), and Route.cpp's, ColStore.cpp's
and conversations.cpp's functions that are Android's separate objects (ordz; they need config/matched).
