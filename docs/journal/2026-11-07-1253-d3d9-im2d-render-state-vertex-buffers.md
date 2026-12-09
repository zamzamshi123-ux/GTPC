# 2026-11-07: d3d92drend, d3d9rendst and d3d9vertexbuffer

**Done:** part 2 of #341 (branch `chunk-341-d3d9-part2-zsrv`): three more of rwcore.lib's D3D9 driver objects, each in
its own file under `src/RenderWare/driver/d3d9/`. `d3d92drend.c` (`7fb480`-`7fc1ff`): 4 of 7 match. `d3d9rendst.c`
(`7fc200`-`7fed4f`): 34 of 39 match. `d3d9vertexbuffer.c` (`7f5500`-`7f5eef`): 6 of 13 match. The other 15 are drafts,
each saying what differs. Built on #956's `d3d9device.h` and `d3d9raster.h`, adding `_RwD3DDevice`, `dgGGlobals` and
the raster extension's texture and palette.

**Learned:** the SDK objects have the game's bytes and keep their statics' names, so `fdiff.py` against them compares
whole functions with relocation names and shows at once which compile identically. Most of what's left is the 9044
compiler: where it puts prologues, its register rotation in a switch, its inlining budget, and that it orders file
statics' loads and stores like an extern's (two new files in [symptoms](../symptoms/)). Five static setters that cl
gave a register convention match as externs, the #457 family (#967).

**Decided:** the struct types and the fields of `_RwD3D9StateCache` have no names in the SDK's headers, so theirs are
ours, named after the render state each one keeps; functions and globals keep the SDK object's symbols. `dgGGlobals` is
an untyped struct with only its first field known.

**Next:** `d3d9device` (`7f5ef0`-`7fae3f`) is the last of these objects and still free. The drafts here are worth one
more look with the externs of #967 in mind (`RwD3D9CreateVertexBuffer` came close with all its statics extern).
