# VC6: a pointer step written in each case colours the outer loop's counter first

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** under VC6, two nested loops whose inner body is a `switch` with a pointer step after it (`switch (bits &
3) { case 0: *p = a; break; ... } p++;`), the inner count a C2 down-counter: the outer counter and the down-counter
have each other's registers (original: outer counter `esi`, down-counter `edi`), and nothing in the loops' own text
moves them. `_rwD3D9DecompressDXT1` (81e720), DXT3 (81ea70) and DXT5 (81edc0) all had it through the inlined
`DecodeColorBlock`, and many forms had been tried on it (d3d9dxttex.c's notes: declaration orders, while and
count-down loops, steps in the for statements).

**Try:** the step in each case, and a `default:` with only the step: `case 0: *p = a; p++; break; ... default: p++;
break;`. VC6 merges the five steps into the one block the original jumps to (its out-of-range `ja` goes to the `add`,
so the default stepping is the original's too), but it colours the registers before it does, with the pointer referred
to in each case block and not in the inner loop's last block. In the logging VC6, DXT1's row counters went from prio
-24 and -48 (down-counters 16 and -16) to -88 and -88 (down-counters -144 and -176), so the row counter is coloured
first and takes `esi`. With that, DXT1 matches, DXT3's draft compiles to the original's bytes, and DXT5 has one pair
of adds left swapped (solo97, 2026-11-15).
