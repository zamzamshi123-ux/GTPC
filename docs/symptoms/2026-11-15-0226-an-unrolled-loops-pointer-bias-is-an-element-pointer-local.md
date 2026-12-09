# An unrolled loop's pointer bias one element off is an element pointer local

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: loops

**Symptom:** a loop cl unrolls by four reads the same fields in the same order as the original, but with every
displacement 4 (one element) apart: the palette search in `D3D9RasterClearGeneric` (4caea0) has `add eax, 6` before the
loop and `[eax - 6]`, `[eax - 5]` ... `[eax + 9]` in the four copies, where `palette[i].red - packed->red` and the like
gave `add eax, 2` and `[eax - 2]` ... `[eax + 13]`.

**Try:** a pointer to the element, declared in the body: `const RwRGBA *entry = &palette[i];` and `entry->red` and so
on. That gave the original's `add eax, 6` and offsets exactly, and 72 to 39 masked instructions. A pointer stepped in the
loop's header instead (`palette++`) gives an `add eax, 4` per copy, which the original doesn't have.
