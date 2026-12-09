# VC6: two reloads at an inner loop's exit can swap with the declaration count

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** under VC6, the block at an inner loop's exit reloads two values the loop's body clobbered, and the two
loads are the other way round from the original's (`mov ebx, [image]; mov edx, [y]` against `mov edx, [y]; mov ebx,
[image]`). The scheduler log shows them as a region of their own with equal priorities, so they're issued in the order
they were inserted.

**Try:** the declaration count ahead of the inlined callee's locals. In `_rwD3D9RasterSetFromImage` (8001e0, the
A4R4G4B4 loop of the inlined D3D9Raster16LinearSetFromImage), removing an unused local of the caller (`palettised`)
put y's reload first, as the original has it. Unused `RwInt32 dummy;` declarations after the caller's `format` then
give: 0 the original's order, 1 to 4 the other, 5 to 64 the original's, 65 to 68 the other, 69 the original's: a window
of four in every 64, so the function is count-fragile there. The same swap in `_rwD3D9ImageFindFormat` (7ffff0, the
palette helper's height against the image parameter) didn't move with any count of declarations in the caller, the
helper or at file scope (1 to 67), nor with the helper's parameters, so the count is one lever but not the only one
(solo98, 2026-11-15).
