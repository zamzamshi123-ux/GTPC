# A sum of one of C2's temporaries and a local is ordered by the pool the local is numbered in

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: order

**Symptom:** `a + half + offset`, with `half` a product cl shares between four calls, adds the offset before the half
where the original adds the half first, and two 4-byte slots of the frame are swapped with it. `CHud::DrawCrossHairs`
(58e020): `fadd fOffsetx; fadd tv` for the original's `fadd tv; fadd fOffsetx`, and `fOffsetx` at `[esp+18h]` for 14h.

**Try:** read the `commute` line. Once the product is a temporary (`tv1315$1315`, hash `(1315 mod 1024) * 64 = 48c0`)
it's a single operand like the local, and the higher hash goes first. A local's hash is its number times 32, and the
first pool only holds 31 symbols, numbered at their first reference in the IL: the two crosshair branches ahead (twelve
named floats and eighteen CRect and CRGBA temporaries) fill it, so `fOffsetx`, declared in the third branch, is `$644`
(5080) and beats the temporary. Referred to before those branches it's `$4` (0080) and the temporary goes first, as in
the original. Here that's `float fOffsetx = 0.0f, fOffsety = 0.0f;` at the function's top (dead stores, which cl drops),
a FAKEMATCH (#2197): what the original had ahead of them isn't known, only that their numbers were under 582.

The frame then needed the offsets below both halves (10h, 14h, then 18h, 1Ch), with all four at 6 references. The list
orders equal counts by where each reaches its count, which gives half, offset, half, offset; the original's order needs 7
for the offsets. `fOffsetx = fOffsety = 0.0f;` in each arm of the test above them, instead of once after it, gives the
same code (cl cross-jumps the copies) and 7 references, as the frame is packed first (2026-11-13-0710). Named locals for
the halves gave the sum's order too, but then the halves are computed x first and get slots of their own.
