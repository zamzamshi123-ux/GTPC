# VC6: a nibble store that reloads the byte in its else is two compound assignments, `&=` then `|=`

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: order

**Symptom:** a RenderWare store of a nibble into a byte (`*p = (*p & 0xf0) | (n & 0x0f)`, the high one `(*p & 0x0f) |
(n << 4)`) under an `if`/`else`, where the original loads `*p` once ahead of the test (`mov bl, [ecx]` before the `je`),
does the `and` before the `shl` in the then arm, and in the else computes `*p ^ n`, reads `*p` again and uses VC6's
xor form (`xor bl, al / mov al, [ecx] / and bl, 0fh / xor al, bl`); VC6 gives the single assignment a load after the
test in each arm, the `shl` first, and in the else a copy of the byte instead of the second read. Seen in
`RwPalQuantMatchImage` (80bf20, palquant.c), 12 instructions off in both packed loops.

**Try:** libGTASA's line table, as each arm there is two rows on two lines, with an operation and its store at one
column (977:43 and 978:43; 983:43 and 984:43, `nodeIndex & 0x0f` at 984:56), which is a compound assignment's shape:
`*p &= 0x0f; *p |= n << 4;` and `*p &= 0xf0; *p |= n & 0x0f;`. Under VC6 those matched the function. Rows on separate
lines also mean the original had the loop written out, not a macro (Android's MATCHPACKED puts it on one line).
