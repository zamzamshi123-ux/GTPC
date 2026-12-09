# A C global without a value is a common in cl 13, so one inside a file's `.bss` needs an initialiser, and so does everything after it

Family: data

**Symptom:** a RenderWare C file's `.bss` in the game has globals that the SDK object of the same file has as commons
(no section, room given by the linker), between globals of the file's own section. d3d9raster.c's
`_rwD3D9PixelFormatInfo` (0x200 bytes) and `_RwD3D9RasterExtOffset` are commons in rwcore.lib's d3d9raster.obj, and
the game's b4e770-b4ea04 has them right after `_RwD3D9QuadVerts`, followed by the palette statics and
`VideoMemoryRasters`.

**Try:** give each such global a value (`= 0`, `= {0}`, `= NULL`). In cl 13's C a tentative definition (`RwInt32 x;`)
is a common; with an initialiser it goes into the file's `.bss`. As zero-initialised globals come after the plain
ones there, in definition order (datF found the same in this C file as
[11-20-1342](2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md)
describes for C++ under `/Yu`),
every global the original has after them needs a value too, and only the ones ahead of them stay plain. datF's
d3d9raster.c (#3661, class K notes):

```c
_rwD3D9FormatInfo _rwD3D9PixelFormatInfo[MAX_PIXEL_FORMATS] = {0};
RwInt32 _RwD3D9RasterExtOffset = 0;

RwRaster *_RwD3D9CurrentRasterTarget = NULL;
...
static RwIm2DVertex _RwD3D9QuadVerts[4];
...
static RwUInt32 MaxPaletteIndexFree = 0;
...
static _rxD3D9VideoMemoryRaster *VideoMemoryRasters = NULL;
static RwFreeList *VideoMemoryRastersFreeList = NULL;
```

That gives the original's b4e770-b4ea04 in the SDK object's order with the two former commons after the quad's
vertices. Where the original has no room for a global in any file's section, it stays a common:
[11-21-0055](2026-11-21-0055-a-commons-alignment-gap-is-the-room-of-whatever-the-linker-laid-out-before-it.md) for
where those go.
