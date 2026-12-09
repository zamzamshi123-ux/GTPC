# VC6: a variable set in both arms of a test is stored once after the join

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** under VC6, a variable that lives in memory and is conditionally replaced (`image = imageIn;` early, then
`if (...) image = RwImageCreateResample(image, ...);`) is stored to its slot twice in the draft, once where it's loaded
and once after the call, where the original stores it once, after the two paths join. Its uses ahead of the test read
the parameter (`push ebx` from `mov ebx, [esp+238h]`) as the draft's do.

**Try:** set it in both arms, the parameter as the else: `if (raster->width != ((RwImage *)imageIn)->width || ...)
image = RwImageCreateResample((RwImage *)imageIn, ...); else image = (RwImage *)imageIn;`, with the earlier uses
reading the parameter. Both arms end in the same store, which VC6 sinks into one after the join (the else's copy is
coalesced away). In `_rwD3D9RasterSetFromImage` (8001e0) this took the draft from 17 lines off to 14 and the size to
the original's. In the same function a flag kept in a local (`palettised = format & (PAL4 | PAL8)`, tested twice) was
the original's code only as the expression written in both tests: VC6 then works the mask out in a copy of format
(`mov eax, ebp; and eax, 6000h`) and keeps it in a slot for the second test, where the local had it mask format's own
register (solo98, 2026-11-15).
