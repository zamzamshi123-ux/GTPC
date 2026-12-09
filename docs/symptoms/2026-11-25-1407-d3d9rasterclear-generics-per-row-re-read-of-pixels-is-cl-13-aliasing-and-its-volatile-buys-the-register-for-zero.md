# D3D9RasterClearGeneric's per-row re-read of `pixels` is cl 13 aliasing, and its volatile buys the register for zero

Family: locals

**Symptom:** a tag in src/Game/RwStuff/ gets grouped with the RenderWare VC6 volatiles because the code is RW
driver code. D3D9RasterClearGeneric (4caea0, #2726) reads `pixels` through a volatile at the unlock
(d3d9raster.c:1413), and its comment says the volatile "keeps pixels in its slot, read each row". But d3d9raster.c
is under src/Game/, and build.py compiles only paths with a `RenderWare` component with VC6
([the compilers](../decompiling.md#compiler)), so it's cl 13's. And the per-row read isn't what the volatile does.

**Try:** check the compiler first, then what the volatile changes. vcv (2026-11-25, d042e0c29, try-func on the
whole file) found:

- The per-row re-read of `pixels` (`[esp+28h]` each row) is natural aliasing. `pixels`' address goes to the lock call,
  so it escapes, and the rows store through `RwUInt32 *`, `RwUInt16 *` and `RwUInt8 *` pointers that may point at it.
  It needs no volatile.
- The volatile at the unlock buys the register for the zero constant. The plain unlock argument is 353 bytes off from
  +fa: `xor ebx, ebx; cmp eax, ebx` at the pool test, where the exe has `test eax, eax` and the `xor edi, edi` before
  the lock.

So #2726's last part is a cl 13 register question (a constant's range, as in
[the register allocator](../decompiling.md#the-register-allocator)), not a VC6 re-read, and vcv's VC6 model doesn't
reach it. It stays tagged. vcf (#4138) found how the volatile does it, from cl 13's colour lines: it ends `pixels`'
long range before the unlock, which drops raster's priority below the row counter's, and rewrote the tag comment
([11-25-1543](2026-11-25-1543-a-volatile-read-at-a-call-can-buy-a-register-permutation-by-taking-a-long-ranges-reference-out-of-a-block-which-lowers-another-ranges-priority.md)).
