# zlib and libpng take RenderWare's flags, and /MT doesn't change their bytes

Family: tools

**Symptom:** libsource.py compiled zlib and libpng with `/O2 /Gy /G5 /Ob2` and no `/MT`, so their objects asked for
LIBC (`/DEFAULTLIB:"LIBC"`) next to the game's and RenderWare's LIBCMT, and link7.py needed `/NODEFAULTLIB:LIBC`.
The default library isn't in the image, and the code can't show it either: the only C runtime names the exe's zlib
and libpng members call are `malloc`, `calloc`, `free`, `_setjmp3`, `longjmp`, `pow`, `strtod` and `_fltused`, none of
which VC7's headers declare differently under `_MT` (that's `errno`, `_doserrno`, the `is*` macros, `MB_CUR_MAX` and
`getc`/`putc`, none of them used).

**Try:** they're members of RenderWare's rtpng.lib (the SDK's has them, built as its rtpng.obj is), so they take
RenderWare's whole build setting, `/O2 /Gy /GX /MT /G5 /Ob2`, as build.py compiles src/RenderWare (#3752). Every
section of all 25 objects but `.drectve` (now LIBCMT and OLDNAMES) and `.debug$S` (the object's path) is the same as
before, and LINK links with no LNK4098 and no `/NODEFAULTLIB`. The SDK's own RenderWare objects have no default
library at all (`/Zl`), and its `gzio.obj` reads the global `errno` and rttiff's `tif_print.obj` `__pctype`, so the
SDK was built without `_MT`; nothing in the exe tells GTA's RenderWare build apart from that, and build.py's `/MT`
for RenderWare is what this follows.
