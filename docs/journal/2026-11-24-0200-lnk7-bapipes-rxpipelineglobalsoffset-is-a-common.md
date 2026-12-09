# 2026-11-24: lnk7, bapipe.c's _rxPipelineGlobalsOffset is a common (#3736)

**Done:** src/RenderWare/src/pipe/p2/bapipe.c defines `RwInt32 _rxPipelineGlobalsOffset;` with no initialiser. VC6
makes a C global with no value a common, which has no section; config/data/'s row (c9bc60, 0x20) gives it its room in
the matching build as it does RenderWare's other commons (build.py's common rows). No byte of the build changes.

**Why:** the original has it at c9bc60, among RenderWare's commons at the end of `.bss` (`_resourcesModule` at
c9bc58, `_RwD3D9D3D9ViewTransform` at c9bc80), where LINK 7.0 puts every common. With `= 0` VC6 put it in bapipe.obj's
own `.bss`, so under LINK it came at c9a6d0, after rwcore's p2core.obj, 0x1590 early, and every common after it was
0x20 early. As a common, LINK's map has it at c9bc60 and all of RenderWare's, D3DX's and LIBCMT's commons where the
original has them (`link7.py --emulate-order --emulate-copies --compare`'s drift points: c9bc60 -0x1590, then
-0x20 to the end of `.bss`, before; nothing from c9b0c0 on, after).

**Gates:** see the pull request.
