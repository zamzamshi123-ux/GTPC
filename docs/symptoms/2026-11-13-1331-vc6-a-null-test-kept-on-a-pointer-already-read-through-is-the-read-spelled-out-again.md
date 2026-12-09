# VC6: a NULL test kept on a pointer that was already read through is the read spelled out again, not through the pointer

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** a RenderWare draft under VC6 searches a list for an object, keeps it and tests it afterwards
(`if (RwObjectGetType(object) == rpLIGHT) { light = object; break; } ... if (light != NULL && ...)`). VC6 threads the
`break` past the NULL test and emits no test at all (`cmp byte ptr [eax-8], 3; je found` ... `found: mov al, [eax-7]`),
as it takes a pointer it has read through for non-null; the same happens with no offset, a local for the type, or the
pointer assigned at every turn of the loop. The original keeps the pointer in a register inside the loop and still
tests it where the `break` lands
(`mov bl, [eax-8]; lea ecx, [eax-8]; cmp bl, 3; je found` ... `found: test ecx, ecx; je else; mov cl, [ecx+1]`), and
falls into the `else` with no test when the loop ends. `CalculatePerturbedUVs` (8149e0).

**Try:** read the member through the expression the pointer came from, not through the pointer:
`object = rwLLLinkGetData(cur, RwObjectHasFrame, lFrame); if (RwObjectGetType(rwLLLinkGetData(cur, RwObjectHasFrame,
lFrame)) == rpLIGHT) { light = object; break; }`. VC6 then has no read through `object` to go by: it computes the
pointer next to the load (the `mov bl` / `lea ecx` pair, the byte in a register of its own) and keeps the test on the
`break`'s path, while the loop's own exit still goes straight to the `else` (there the pointer is the constant NULL).
The tell is the pair: a byte loaded into a register and compared, with a `lea` of the same address beside it.
