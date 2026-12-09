# A constant colour keeps a loop rolled, where a colour from a variable is unrolled eight times

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: loops

**Symptom:** the original fills a vertex buffer in one rolled loop (`mov [eax+18h], edi` with `edi = 80000000h` set
ahead of it, the position copied through `edx`, `add eax, 24h`, `cmp eax, end`, `jl`), and Android's `for (C = 0; C <
32; C++)` comes out unrolled eight times (374 bytes off). Android's line table puts the original's test and step on a
`for` header line. `CRope::Render` (556800), whose loop is `RwIm3DVertexSetRGBA(&v[C], 0, 0, 0, Alpha);
RwIm3DVertexSetPos(&v[C], aCoors[C].x, ...)` with `UInt32 Alpha = 128;`.

**Try:** look at what the loop's colour (or other invariant) is. With a plain local, even one that's only ever 128,
cl 13 unrolls the loop. With a constant, it leaves the loop rolled and gives the original's bytes: the literal `128`
in the macro, `const UInt32 Alpha = 128;`, or no Alpha at all. Here Android's DWARF settled it. Its `Alpha` is a
`UInt32` declared after `DefinedState()` with `DW_AT_const_value 120`, while every vertex Android writes gets alpha
128 (`0x80000000`). So the colours were the literal 128 and Alpha was an unused local (FAKEMATCH #788 closed).

Other forms of the loop with the variable colour, all against the original:

| Form | Result |
|---|---|
| a `do ... while (++C < 32)` (the FAKEMATCH it replaces) | rolled, match |
| `C != 32` | rolled, 1 byte off (`jne`) |
| `32 > C` | rolled, match, but Android's step column is the `<` of `C < 32` |
| an Int8, UInt8, UInt16 or Int16 C | rolled, but counts down (184 bytes) |
| `C <= 31`, `++C`, `C += 1`, a `while`, `long` or `UInt32` C | unrolled (UInt32 326 bytes, the rest 374) |
| the bound in a local, a `const` local, or brackets round the test | unrolled (374 bytes) |
| C declared in the `for` | unrolled (374 bytes) |
| C used after the loop | unrolled (374 bytes) |
| a second pointer stepped in the header | unrolled (374 bytes) |
| SetPos first | unrolled (374 bytes) |
| the stores written out without the macros | unrolled (374 bytes) |

The logging compiler doesn't log the loop optimiser, so why a variable term stops it isn't read off C2.
