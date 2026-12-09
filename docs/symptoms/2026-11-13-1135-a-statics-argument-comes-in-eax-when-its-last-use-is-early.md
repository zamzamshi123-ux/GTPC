# A static's pointer argument comes in eax, with a copy to a saved register, when the source reads it late

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: calls

**Symptom:** a `static` function with callers only in its file takes all its arguments on the stack, and a frame 4
bytes smaller than the original's (cl puts a local in the dead argument's slot), where the original takes the first in
`eax` and copies it at once (`mov edi, eax`). Its caller, also static, then takes its own arguments in other registers
(`edx`, `ecx`, `eax` for the original's `eax`, `edx`, `ecx`), and that caller's callers are each 3 instructions off.
`rwD3D9RasterCopyQuad` (4caae0), `rwD3D9RasterRenderGeneric` (4cad90), `_rwD3D9RasterRender`, `...Fast` and
`...Scaled` (4cae40-4cae80). The allocator's log has the argument almost last (`_raster$ prio=14 ... free: ebp`).

**Try:** look at what the original still has in registers late in the function. Here it keeps the raster's two
offsets in `eax` and `edx` from the source rectangle down to the `POINT` built in two of the last arms, with a copy
for the rectangle's own member (`mov ecx, eax / mov [left], ecx / add ecx, esi`). `point.x = raster->nOffsetX;
point.y = raster->nOffsetY;` (the raster read again) in place of `point.x = srcRect.left; point.y = srcRect.top;`
gives exactly that, the argument arrives in `eax`, and the function went from 190 aligned lines to 24. The three
wrappers and the caller then matched without a change of their own (the caller with its second `switch`'s cases
reordered, below).

Also seen there: changing which parameter a loop walks (`while (raster->parent != raster) raster = raster->parent;`
with a copy kept for the offsets) gives the `eax` arrival too, with the copy in another register, so an argument cl
would leave on the stack can be one the source assigned to.

`rwD3D9RasterRenderGeneric`'s two nested switches share the call of `rwD3D9RasterCopyQuad`: the original lays both
switch heads out first and keeps the second switch's copy. With the copy's case first in the second switch (then the
`return FALSE` case, then the cases that render a quad) cl does the same.
