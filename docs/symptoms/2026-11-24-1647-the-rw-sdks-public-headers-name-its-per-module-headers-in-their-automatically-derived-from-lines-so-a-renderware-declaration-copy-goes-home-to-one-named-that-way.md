# The RW SDK's public headers name its per-module headers in their "Automatically derived from" lines, so a RenderWare declaration copy goes home to one named that way

Family: tools

**Symptom:** a RenderWare `.c` file (or a game file that calls RW driver code) declares an RW function itself, often
in a block in the middle of the file. That's a declaration outside its home (#4061), but the SDK ships only
rwcore.h, rwplcore.h, rpworld.h and the plugin headers, which hold the public API and not these internals. So there's
no SDK header to include, and you need a home and a name for it.

**Try:** take the home's name from the SDK's own concatenated headers. Each public header is built from per-module
headers, and each section starts with `/*--- Automatically derived from: C:/daily/rwsdk/<path> ---*/`. The d3d9
rwcore.h has 41 of these lines, rwplcore.h 27 and rpworld.h 22, under
`deps/rw36/RW36/Graphics/rwsdk/include/d3d9/`. Some examples:

- `driver/d3d9/d3d9device.h`, rwcore.h:1188;
- `src/batextur.h`, rwcore.h:2341;
- `src/plcore/bamatrix.h`, rwplcore.h:3754;
- `world/baclump.h`, rpworld.h:2460.

So the SDK's sources had one header per module, named after its `.c`. A home with that name, in the module's folder,
is backed by the SDK. rwd (#4094) moved all 162 src/RenderWare rows and the 32 RW-driver rows in game files into home
headers, 10 of them existing and 26 new (aud49's count; the PR title says 25). Of the new ones, 20 are named in those
lines. The other 6 are named only after their file, which is a plain form: baprocfp.h, x86matml.h and x86matvc.h for
`.asm` files, and skind3d9generic.h, ssematbl.h and x86matbl.h for the skin plugin. None of the 86 names declared
there is also in an SDK header. The SDK's own pattern also covers one game header: TexturePool.h declares gtaD3D9*
inside `#ifdef _D3D9_H_`, as rwcore.h guards its D3D9 declarations, with the definitions' types, so three call sites
cast their `void **` out-pointers.

Moving prototypes from mid-file blocks into headers read at the top cost VC6 nothing: about 40 moved with no byte
change. d3d9device.c's interleaved includes don't hold up its own bytes. Only the four count-fragile RW functions
limit where a home's declarations can go:

| function | home that broke it (on #4094) | tagged copy (gone since #4103) |
|---|---|---|
| _rwMatrixOpen 7f16c0 (bamatrix.c), RpClumpClone 749f70 (baclump.c) | _rwMatrixOpen/Close in bamatrix.h (+0x96, +0x170) | badevice.c:32-39 (at 0eb8c39fb) |
| _rwTextureOpen 7f3ea0 (batextur.c) | _rwTextureOpen/Close in batextur.h (+0xd2) | badevice.c:32-39 |
| RpClumpClone 749f70 | _rpClumpOpen/Close in baclump.h | baworld.c:50-54 (at 0eb8c39fb) |
| _rwD3D9RasterSetFromImage 8001e0 (d3d9convrt.c) | none: its room went -12..+32 to -31..+23 | |

One more tag, from the same PR, has nothing to do with VC6: D3D9RenderNotLit/PreLit stay in CustomCarEnvMapPipeline.h
(CustomCarEnvMapPipeline.h:164), because that header is in the precompiled header and their home isn't. The move
would be -6 in every unit. The tag's comment blamed Stats' -1..+1 room, which was stale. cmk2 (#4098) measured that
the unit it breaks is EventHandler, and rwm (#4103) found PedGroup too, and reworded the tag to say so. The three
VC6 tags in the table went in #4103, each paid in its own unit
([11-24-2113 (VC6)](2026-11-24-2113-vc6-count-windows-wrap-mod-64-too-so-measure-a-renderware-home-by-a-pad-sweep-at-the-home-header-with-the-move-applied.md)). RW
rooms after #4094: d3d9convrt -31..+23, bamatrix -31..+2, baclump -22..+1, batextur -22..+8. The lead was
d3d9rendst.h, which held d3d9device.c's `_RwD3DDevice` and `dgGGlobals`. dcl3 (#4099) moved both to the end of
d3d9device.h's `extern "C"` block, and TexturePool.cpp's tagged copy of `_RwD3DDevice` went with them. That block is
+6 for d3d9convrt's 8001e0, whose room went to -31..+17. The other RW rooms didn't change. How dcl3 chose each home is
in
[11-24-2045 (homes)](2026-11-24-2045-a-declaration-scanner-row-is-home-in-androids-header-then-the-sdk-modules-then-the-definers-so-a-pc-only-name-in-its-definers-own-header-stays.md).
See also the rpdbgerr.h route
([11-24-1405](2026-11-24-1405-the-sdks-rpdbgerr-h-can-be-included-with-a-one-line-rpplugin-h-in-the-including-files-folder-so-a-renderware-files-own-rwerror-copy-goes-home.md)).
