# A signed char masked as unsigned keeps its movsx, and a ternary bit test ands al

Family: flow

**Symptom:** a small function sign-extends a byte and then masks it (`movsx eax, byte ptr [eax + 2]; and eax, 0FFh`),
where every `int` form of `p[2] & 0xFF` (casts to `UInt8`, `LOBYTE`, an 8-bit bitfield) gives cl's folded
`movzx eax, byte ptr [eax + 2]`. Or a one-bit test of a dword ends `shr eax, 18h; and al, 1`, where `(n >> 24) & 1`,
`(n & 0x1000000) != 0` and a `UInt32` bitfield all give `and eax, 1`.

**Try:** for the first, a signed byte and an unsigned AND: `(UInt32)p[2] & 0xFF` with `p` a `const Int8 *` (the game
builds with /J, so plain `char` is unsigned and gives `movzx` whatever the mask). cl folds `movsx` and a mask into `movzx`
only for an `int` AND. Once the byte has been converted to unsigned, it keeps both. For the second, a
ternary to `bool`: `return n & 0x1000000 ? true : false;` gives the byte `and`. Both matched: osw.cpp's 747140 and 747130 (dec3), which dec1 had left (2026-11-16-2123).
