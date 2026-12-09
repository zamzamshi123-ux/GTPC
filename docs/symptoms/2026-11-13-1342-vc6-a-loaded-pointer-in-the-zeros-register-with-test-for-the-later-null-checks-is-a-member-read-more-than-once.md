# VC6: a loaded pointer that takes the zero's register, with `test` for the NULL checks after it, is a pointer whose member the source reads more than once

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft under VC6 keeps a zero in a register for the whole function and compares every pointer
with it (`xor ebp, ebp` ... `cmp esi, ebp` ... `cmp edi, ebp`), and loads a pointer into the register its own base was in
(`mov edx, [edx]; mov dl, [edx+23h]`). The original has the zero in another register only down to that load, which
takes it (`mov edi, [edx]; mov dl, [edi+23h]`), and tests pointers with `test r, r` from there on; two registers are
swapped throughout. `SortPolygons` (759640, bameshop.c), a draft through several passes: the value read is tested
against three constants, written as Android's `switch (RwRasterGetFormat(rasterA) & rwRASTERFORMATPIXELFORMATMASK)`.
By the earlier passes' notes, NULL initialisers, `!= NULL`, statement orders and where the rasters are declared
don't move it. The row for
`CHeli::ProcessControl` in decompiling.md (a zero in ebp down to the choice of a target, then `test r, r`) is the
same shape.

**Try:** write the tests so that the source reads the member through the pointer each time:
`if ((RwRasterGetFormat(rasterA) & MASK) == rwRASTERFORMAT1555 || (RwRasterGetFormat(rasterA) & MASK) ==
rwRASTERFORMAT4444 || (RwRasterGetFormat(rasterA) & MASK) == rwRASTERFORMAT8888)`. VC6 still makes one load of the
three reads and the same `cmp`/`je` chain as the switch, but the pointer is now live past the load, so it can't share
the loaded value's register and takes a callee-saved one: the zero's, whose last use in that stretch is just above.
With its register gone the zero's range ends there, and the later NULL checks are `test`s. A local for the masked
format, tested three times, is one read and gives the switch's code. The tell is the pair of registers at the load:
`mov r1, [r2]; mov r2l, [r1+N]` has the pointer outliving its first read, `mov r2, [r2]; mov r2l, [r2+N]` doesn't.
