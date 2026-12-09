# 2026-11-23: #3750 (hdr) landing tpl's `#pragma hdrstop` precompiled header

**Asked:** land tpl's branch `tpl-pch-hdrstop-wip` (journal 2026-11-23-0930-tpl-*): merge main into it, find a backed
payment for StencilShadows.cpp's RenderStencilShadowVolumes (710d50), which still differs with the 18 symbols paid in
the precompiled header, and check every fragile function, `.bss` and the VS.NET 2002 project.

**Baseline** (main 73a51dc49, built in this worktree: `matches`): `link7.py --compare` 811 of 11810 functions out of
place, in 147 of 470 objects. The branch merged with main (0fd9dd462): try-func on StencilShadows.cpp, 710d50 alone
differs.

**Notes as I go:**
- 710d50's top-of-file map on the merged branch (`count-windows.py --only StencilShadows --shifts -32:31`): matches at
  -32..-4 and +7..+21, as tpl had.
- il-dump of StencilShadows.cpp, main against the branch: the named symbols that differ are 4, all +11: CRect's
  4-float constructor (12625), `TempBufferRenderIndexList` (13240) and two CSprite2d members, which come in through
  loadingscreen.h's `#include "../Renderer/sprite2d.h"`, the last header of the precompiled header. They sit after
  weather.h's 10 and tag.h's 1 and before loadingscreen.h's 7. `TempBufferRenderIndexList` is 710d50's key in the
  precompiled header (2026-11-21-1049's table), so the payment put the key 11 on: fmc's lesson
  (2026-11-23-0600-*) again. The instances' 18 were numbered at the very end of main's `.pch`, after it.
- weather.h's and tag.h's 11 taken out and 11 scratch externs put right after loadingscreen.h's sprite2d.h include:
  710d50 matches. Split x before the include and 11 - x after it: matches for x = 0..7, differs for 8..11. So at most 7
  of the 18 can come ahead of the key.
- What Android's loadingscreen.h has after its includes that ours lacks: `extern "C" bool bLoadingScene;` ("defined in
  streaming.cpp"), `void Pump_SwapBuffers();` ("defined in Main.cpp"), and the in-class inline `Pump()` (the DWARF's
  loadingscreen.h has `static void Pump();` between NewChunkLoaded and SetChunksToLoad). As declarations only they're 3,
  so 10 after the key and 8 ahead: one short. With Pump's Android body they're 7 (14 after the key), and 4 go ahead:
  two of weather.h's five `Stored_` statics (Stored_OldWeatherType and Stored_NewWeatherType, Android's first two), tag.h's
  CreateTagPipeline out. il-dump: `TempVertexBuffer` 68985 as main's, `TempBufferRenderIndexList` 13244 (+4).
  `bLoadingScene` is plain `extern bool` here: PC's is `?bLoadingScene@@3_NA`, C++ linkage, and our streaming.cpp
  defines it so.
- Every fragile function in that state (`count-windows.py --shifts -8:8`, against main's matching build, nothing
  rebuilt): all match at 0. Room: 52fe10 -1..+1, 55a780 -0..+1, 5f8180 -1..+4, 4e6f60 -0..+7, 51a740 -8..+0, 5bd830
  -2..+8, 710d50 -8..+3; the other eleven (41da30, 42f3c0, 430050, 49b6a0, 518500, 51b120, 51b850, 4c2610, 4087e0,
  6f8170, 4e4840, 4e6c30) -8..+8.
- Merged main again (b1d93f854, with tpl's #3896 docs: the symptom's last paragraph now says where the 18 went).
  build.py `matches`; `link7.py --compare` 808 of 11810 functions out of place in 146 objects (main 811 in 147),
  `.bss` 239 of 241 objects laid out as the original's, as main; COMDATs 7, as main.
- The final tree's fragile map (`count-windows.py --shifts -16:15`): every function matches at 0. Room: 4e6f60 -0..+7,
  430050 -8..+15, 51a740 -12..+0, 52fe10 -1..+1, 5bd830 -2..+15, 55a780 -0..+1, 5f8180 -1..+4, 710d50 -16..+3,
  4e4840 -16..+14; 41da30, 42f3c0, 49b6a0, 518500, 51b120, 51b850, 4c2610, 4087e0, 6f8170 and 4e6c30 -16..+15.
  gen-ide.py --check passes (the VS.NET 2002 project generates as committed); VS.NET 2002 itself can't be run here.
- Merged main again (cba3f7108, lnk5's #3902, which touches carctrl.cpp and Camera.cpp; then bf09f3f3c, docs only) and
  ran every gate on that tree: build.py `matches` (23343eaae1b8ec10, the patched exe's sha256 equal), try-func --all 0
  failed, `--nonmatching --link-only` built, check-relocation 0 unexplained, link7 --nonmatching --check exit 0,
  gen-ide.py --check exit 0, check-build-tools 0 problems. `link7.py --compare`: 807 of 11810 out of place in 146
  objects (lnk5's main not built here for its own count).

**Not needed:** ColTriangle.h's CSerializedColTriangle (tpl's try), Android's Sprite.h `~CSprite()` and any include
for StencilShadows.cpp (Android has no StencilShadows.cpp, and libGTASA's DWARF no line table for it): what moved
710d50 was the precompiled-header key, not its own symbols, which tpl's payment had already put back.

**Learned:** before looking for a unit's own payment, il-dump the unit on main and on the branch and diff by name:
il-dump lists the precompiled header's symbols too, and here the only named ones that differed were four, all in the
header the move's key lives in. "Every named symbol has main's number" has to include those. And a symbol loss at the
end of the `.pch` is paid at the end of the `.pch`: only the last header's (here loadingscreen.h's) declarations after
its includes are fully next to the move.
