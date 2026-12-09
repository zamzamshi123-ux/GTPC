# 2026-11-22: #3752 (lib) RenderWare, libpng and zlib as libraries for LINK 7.0

**Done:** `tools/archives.py` builds RenderWare's libraries with LIB.EXE 7.0 by the new `config/archives.csv`: 13
archives in the RW 3.6 SDK's split and member order (rpanisot, rpworld with all of d3dx9.lib's members, rphanim,
rpskin, rpuvanim, rtanim, rtbmp, rtdict, rtpng with libpng's and zlib's, rtquat, rtslerp, rwcore with d3d9.lib's
imports, rpmatfx), from cl's and ML's objects unchanged. Alone it writes build/lib/; `link7.py` builds them from the
objects it links and gives them on the command line instead of the objects (`--objects` for the old way), with the
other libraries in the original's search order. zlib and libpng are compiled with RenderWare's flags, `/MT`
included, so link7.py's `/NODEFAULTLIB:LIBC` is gone. `--compare` now measures the library members' order as one
sequence and by library, RenderWare's objects as the members they are. ld's link is unchanged; every gate passed.

`link7.py --compare` (ee13b96e4's objects), before / after:
- all library members' code: before, RenderWare, libpng and zlib weren't members; after, 401 pulled of the
  original's 408, 361 in its order;
- RENDERWARE 96 of 96, 93 in order; LIBPNG 14 of 14 and ZLIB 11 of 11, all in order;
- LIBCMT 218 of 216, 179 in order before, 195 after; D3DX9 54 of 60, 46 in order before, 42 after;
- objects whose .text symbols are laid out as the original's: 653 of 879 before, 651 after.

**Learned:**
- The SDK's rpworld.lib is d3dx9.lib's 205 members, byte for byte, plus the 22 world objects, and its rwcore.lib has
  d3d9.lib's 7 import objects: that's why D3DX's code is between RenderWare's in the original and the
  `Direct3DCreate9` delay thunk is among rwcore's members
  ([symptom](../symptoms/2026-11-22-1210-the-rw-sdks-rpworld-lib-has-d3dx9-lib-in-it-and-rwcore-lib-d3d9-lib.md)).
- LINK pulls by the names still unresolved, not by member order: rwcore.lib in three orders pulls the same. Each
  library is searched once a pass, default libraries after the command line's, a default library asked for mid-pass
  in that pass, and one path given twice once
  ([symptom](../symptoms/2026-11-22-1209-link-70-pulls-library-members-in-symbol-order-not-member-order.md)). So the
  original's `d3d9dxttex.obj`, after the system libraries' thunks and before DELAYIMP, says a library with it was on
  the command line again there: link7.py gives rwcore.lib a second time from another folder.
- The C runtime flag can't be seen in the bytes: nothing zlib and libpng call differs under `_MT`
  ([symptom](../symptoms/2026-11-22-1211-zlib-and-libpng-take-renderwares-flags-and-mt-doesnt-change-their-bytes.md)).

**Decided:** the SDK's member order, though it doesn't change the pull order, as it's the evidence there is for the
archives; RenderWare's `/MT` for zlib and libpng, as they're rtpng's members.

**Next:** D3DX's 4 lost are its `cpslegacyprogram.obj` and `cfxlprogram.obj`, pulled among rpworld's members by the five
D3DX strings asm/'s 008dd0cc data names through weak externals. rwcore's `bapipe` and `baerr` come a few members late
and LIBCMT has 195 of 216 in order, from the objects' references. The 44 names only config/aliases/ joins aren't it:
renamed in the objects that ask for them, with no weak externals, every member came in the same order (tried).
