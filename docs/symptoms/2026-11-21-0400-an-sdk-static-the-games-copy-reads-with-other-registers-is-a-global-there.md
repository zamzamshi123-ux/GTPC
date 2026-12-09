# An SDK static whose reader comes out with other registers is a global in the game's copy

Family: data

**Symptom:** a RenderWare file's global, defined `static` as in the SDK object, gives a function that reads it other
registers than the original's: with `static RwRaster *_RwD3D9CurrentRasterTarget`, d3d9raster.c's
`D3D9RasterClearGeneric` (4caea0) has `ecx` where the original has `ebp`, 4 bytes, and the rest matches.

**Try:** make it a plain global. datF (#3661) defined it without `static`, and 4caea0 matched, with the file's `.bss`
still in the SDK object's order:

```c
/* ... _RwD3D9CurrentRasterTarget, a static in the SDK object, isn't one in the game's copy: as a static,
   D3D9RasterClearGeneric's registers come out another way */
RwRaster *_RwD3D9CurrentRasterTarget = NULL;
```

So `static` against global is something cl 13's register choice sees in a reader, not only the symbol's linkage, and
the game's copy of an SDK file needn't have the SDK object's linkage. The other direction, a global that wants to be
`static` so member stores can sink past its loads, is
[11-13-1717](2026-11-13-1717-a-static-global-lets-member-stores-wait.md).
