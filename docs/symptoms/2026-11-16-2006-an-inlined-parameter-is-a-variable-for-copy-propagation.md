# An inlined function's parameter is a variable for copy propagation

Family: calls

**Symptom:** a walk that starts from a GLOBAL (`top = global; while (top->parent != top) top = top->parent;`) copies the
loaded value into the walk's register first and tests through the copy (`mov ebp, ebx; mov ecx, [ebp]; cmp ecx, ebp`),
where the original tests through the global's own register and copies after (`mov ecx, [ebx]; cmp ecx, ebx; mov ebp,
ebx`), and keeps that parent in ecx for the loop's first step. The same walk from a PARAMETER (`top = raster;`) already
tests through the parameter's register: cl 13 rewrites the rotated loop's entry test onto the source only when the
source is a variable when copy propagation runs, and a global's load isn't one yet (its register comes later, from the
partial-redundancy pass that also reloads it after calls).

**Try:** the walk in an inlined static that walks its OWN PARAMETER (`static RwRaster *f(RwRaster *top) { while
(top->parent != top) top = top->parent; return top; }`, called as `dstTopRaster = f(_RwD3D9CurrentRasterTarget);`):
the inlined parameter is a variable holding the global's value, so the test moves onto it. rwD3D9RasterCopyQuad (4caae0)
matched with it (tagged FAKEMATCH #2892, the helper is invented). Plain `static`, `__inline` and `__forceinline` all
work; a helper that walks a COPY of its parameter (`RwRaster *t = p;`), an inline that only returns the global, a
block-local copy, a parent local, the test written on the global, if/do-while and `for` forms don't. The same lever
didn't help 4c4570's folded first NULL tests (the tables passed to an inlined search: same code).
