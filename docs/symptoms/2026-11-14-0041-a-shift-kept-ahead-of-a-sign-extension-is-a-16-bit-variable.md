# A shift kept ahead of a 16-bit sign extension is a 16-bit variable, not an expression

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: locals

**Symptom:** a value is packed into a colour with shifts (`RwIm3DVertexSetRGBA`'s `(a) << 24 | (r) << 16 | ...`). The
original computes the alpha as `imul ecx, ebx; sar ecx, 8; movsx ecx, cx; shl ecx, 8; or ecx, ebp; ...`; ours, with
the alpha written into the macro as `(Brightness * OverAllI) >> 8`, folds the shift into the packing's first
(`imul ecx, ebx; and ecx, 0ffffff00h; or ecx, ebp; ...`, one `shl` fewer). `CSkidmarks::Render` (720640), where
Android writes the expression into both vertices' macros.

**Fix:** the `movsx ecx, cx` is the value passing through a 16-bit variable, which stops cl from merging the right
shift with the left one. Here the product is stored back into `Brightness`, an `Int16`, and the macros take
`Brightness`:

```cpp
Brightness = (Brightness * OverAllI) >> 8;
...
RwIm3DVertexSetRGBA(vert, skidColor.red, skidColor.green, skidColor.blue, Brightness);
```

That gave the original's instructions there (316 bytes to 251 at the time). An `Int16` local of its own for the
product was 4 bytes further off than reusing `Brightness`, and an `(Int16)` cast in the macro's argument 20, once the
rest matched to 5 bytes: the bytes ask for a 16-bit variable, and the reused one was the closest.
