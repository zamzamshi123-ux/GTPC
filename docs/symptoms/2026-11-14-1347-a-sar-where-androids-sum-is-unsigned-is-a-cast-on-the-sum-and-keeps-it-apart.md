# A `sar` where Android's sum is unsigned is a cast on the sum, and it keeps the sum apart from an unsigned twin

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: order

**Symptom:** a shift the original does with `sar`, and the same sum worked out a second time in the original (`lea
edx, [eax + ecx]` for one use, `add ecx, eax` for the other) where cl shares one sum, and Android's text adds an
unsigned getter (`UInt32 GetIndex()`) so that cl gives `shr`. `CCarCtrl::UpdateCarOnRails` (436540): the wobble's x
is `((Seed + Link.GetIndex()) & 7) - 3` and its y `(((Seed + Link.GetIndex()) >> 3) & 7) - 3`. cl drops GetIndex()'s
`& 0x3ff` in both, as `& 7` and `>> 3 & 7` read only the low bits, so the asm adds the whole 16-bit address. A
`*(UInt16 *)&Link` cast for that gave the same bytes as GetIndex(), so it wasn't the difference.

**Try:** a cast to a signed type on the sum in the line that shifts, `(((Int32)(Seed + Link.GetIndex()) >> 3) & 7)`.
It gives the `sar`, and the signed add is an expression of its own, so cl doesn't share it with the x line's unsigned
one: 648 bytes off to 179 (110 once a bracket from the old form went). Place the cast from libGTASA's rows: casts
leave no row in r15c, but the operators' columns give the line's length up to each of them. Here the `&`, `-` and `*`
rows are at Android's columns, so the cast replaces Android's outer `(Int32)(...)` with no characters added. Spelled
`(Seed + (Int32)Link.GetIndex())` it gives the same bytes but is 7 columns off, and `line-diff.py` flags it.
