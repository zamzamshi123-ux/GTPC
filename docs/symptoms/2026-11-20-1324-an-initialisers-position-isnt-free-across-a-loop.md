# An initialiser's position isn't free across a loop

Family: order

**Symptom:** you move a scalar's initialisation to where libGTASA's DWARF declares it, trusting that a scalar's
declaration and scope moves are byte-neutral
([11-19-2311](2026-11-19-2311-invented-locals-against-the-dwarf-half-go-renames-are-free-and-a-scalars-scope-is-free-where-a-cvectors-isnt.md),
[11-20-1050](2026-11-20-1050-a-loop-variable-in-a-block-declared-before-the-header-was-declared-in-the-enclosing-block-and-scalar-scope-moves-are-free.md);
only an address-taken local's store has to stay on its side of a call,
[11-20-1028](2026-11-20-1028-an-address-taken-locals-initialiser-stays-on-its-side-of-a-call.md)), and the function
goes from matching to far off.

**Try:** keep the assignment on the same side of every loop. In `D3D9RasterClearGeneric` (4caea0, d3d9raster.c,
#2726 part 5; rtg, on main 6b7f34e14) `minDistance` and `index` are set after the parent walk:

```c
topRaster = raster;
do
{
    topRaster = topRaster->parent;
}
while (topRaster != topRaster->parent);

palette = (const RwRGBA *)RASTEREXTFROMRASTER(topRaster)->palette->entries;

/* FAKEMATCH (#2726): set after the walk, where the original sets them */
minDistance = 0xFFFFFFFF;
index = 0;
```

Initialised at their declarations (`RwUInt32 minDistance = 0xFFFFFFFF; RwUInt8 index = 0;`), or assigned just before
the `do`, both are 1105 bytes off from +18. Neither variable's address is taken, and there's no call between the positions; the
only thing between them is the loop. crI's free positions were measured in small straight-line cases, and lps3/lps4's
free moves moved declarations while the assignments stayed where they were. So a loop is one more thing that pins where
a value is set.
