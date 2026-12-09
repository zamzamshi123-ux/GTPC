# The SDK's rpdbgerr.h can be included with a one-line rpplugin.h in the including file's folder, so a RenderWare file's own RWERROR copy goes home

Family: tools

**Symptom:** a src/RenderWare file defines its own release `RWERROR`, pasted from `rpdbgerr.h` with the folder's plugin
ID, and the 2026-11-24 ruling counts it as a macro outside its home. The RW table row in
[decompiling.md](../decompiling.md#the-build-the-tools-and-the-toolchain-tools) says to do just that, as `rpdbgerr.h`
includes an `rpplugin.h` the SDK doesn't ship and "so it can't be included". So does
[11-20-0345](2026-11-20-0345-vc6-node-costs-of-the-sdks-release-macros-and-which-levers-they-can-stand-for.md)
("Paste rpdbgerr.h's release block first"). Both are out of date.

**Try:** include `<rpdbgerr.h>` and give the file's folder an `rpplugin.h` of one line, `#define rwPLUGIN_ID` with that
folder's ID. A quoted include is searched for in the including file's folder first and then in the folders of the
files that included it, so `rpdbgerr.h`'s `#include "rpplugin.h"` finds the copy next to the .c. The SDK backs the
pattern (aud45, #4074):

- Its `rpdbgerr.h` (line 48) and `rperror.h` (line 16) both `#include "rpplugin.h"`.
- `rwplcore.h` tests `defined(rwPLUGIN_ID)` (rwplcore.h:2339).
- `rpdbgerr.c` pulls in a per-folder `rperror.def` (rpdbgerr.c:54, 63).

So RenderWare's own tree had one rpplugin.h per plugin folder, and the SDK just leaves them out. The ID is the constant
the folder's `RWERROR` stores in the exe. mac (#4071) did this for 17 VC6 files with nine such headers: world/ (ten
files), world/pipe/p2/mbr/native.c, tool/anim, bmp, dict, png, quat and slerp, and plugin/skin2/d3d9/skind3d9.c. Each
header is one line under a comment, such as world/rpplugin.h's `#define rwPLUGIN_ID rwID_WORLDPLUGIN`. Two cases need
more:

- **The file also includes baerr.h**, whose core `RWERROR` comes first. `#undef RWERROR` ahead of `<rpdbgerr.h>`
  (baclump.c:28-31).
- **The copy set the core's ID.** That's baerr.h's own `RWERRORCORE`. d3d9convrt.c now includes baerr.h
  (d3d9convrt.c:5-6) and calls `RWERRORCORE((E_RW_INVRASTERFORMAT))` (d3d9convrt.c:156), as d3d9dxttex.c and p2define.c
  next to it already did.

The new includes cost VC6 symbols. baclump's room went from -10..+13 to -15..+8, so `rpdbgerr.h` costs it +5, and
d3d9convrt 8001e0 is at -12..+32 from baerr.h. List the rpplugin.h files in the ide/ projects too, as #4071's merge
did.
