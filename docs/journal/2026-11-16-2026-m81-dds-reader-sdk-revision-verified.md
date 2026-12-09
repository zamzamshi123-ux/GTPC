# 2026-11-16: 81f360 RwD3D9RasterStreamReadDDS: the SDK object's "later revision" note checked

**Done:** diffed rwcore.lib's d3d9dxttex.obj, the exe's 81f360 and our draft with registers and esp slots masked.
The SDK object is 614 instructions off the exe (2040 against 1784). 522 of those are whole blocks that only one side
has: the SDK's palettised and luminance code (422 instructions), and the exe's eight `_rwD3D9CheckValidTextureFormat`
sites and 10-bit/16-bit arms (166 instructions). The other 92 are spread through the rest. So the "later revision" note is
right, unlike 75f0b0's. The draft went from 47 to 44 masked instructions off (277 to 273 with registers kept and
jump indexes masked): the three-colour tests lost a `(RwUInt8)` cast (`and edx, 3` as in the exe and the SDK object;
see the symptom file), and the pitch path sets size before stride, so the FOURCC path jumps into its `imul` as in the
original.

**Learned:** the SDK object agrees with the exe at 30 of the draft's 32 differing hunks, but nearly all of them come from
the rotated colours of raster, convert and isCubeMap (and their slots and scheduling). The SDK's function body is too
different to guide those.

**Next:** the colour rotation is still the gap. Checking the RGB cube arms with if/else changed nothing, and the
original's R8G8B8 arm still jumps into the X8R8G8B8 arm's call. Reusing the function's numLevels/i in the alpha scan made
it worse.
