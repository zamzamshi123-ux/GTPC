# An SDK object's function order shows the file's definition order, and VC6 inlines a static defined later

Family: calls

**Symptom:** a RenderWare file compiles to the right bytes for every function, but its object lists the functions in
another order than the SDK's object for it. VC6 emits a static whose caller is defined later once that caller is done,
and the statics a function calls in the order they're defined. In bameshop.c, with TriStripJoin defined before
TriStripStripTris (Android's order), VC6 emits TriStripMeshGenerate, SortPolygons, TriStripJoin, TriStripStripTris and
StripTris's callees. `rpworld.lib`'s `bameshop.obj` has TriStripJoin after TriStripFollow, at the end of that run.
libGTASA's line table agrees: TriStripStripTris's inlined lines are 1056-1403, TriStripJoin's 1733-1899 and
TriStripMeshGenerate's 1916-2149. Defining a static after its caller (with a prototype ahead of it) doesn't stop VC6
inlining it either. TriStripStripTris, defined after TriStripMeshGenerate and made small enough with a helper, was
inlined into it.

**Try:** compare the order of the `.text` sections' function symbols in the SDK's object with ours (a short COFF
symbol walk; there's one per function with `/Gy`). Where they differ, move the definitions until they agree. For the
statics' order inside a run, libGTASA's line table (`readelf --debug-dump=decodedline`, lines grouped by the symbol
they fall in) gives the original's lines. It changed no bytes in bameshop.c, but it's what the original had, and the
order counts where symbol numbers do. Don't count on where a function is defined to stop VC6 inlining it. The SDK
objects have no CodeView locals to read: bameshop.obj's `.debug$S` is only the object's name and the compile record
(front end 12.00.8867, back end 9044, deps/vc6's), and its `.debug$F` is FPO data (locals in dwords, registers saved,
prologue size) that a matching frame already has.
