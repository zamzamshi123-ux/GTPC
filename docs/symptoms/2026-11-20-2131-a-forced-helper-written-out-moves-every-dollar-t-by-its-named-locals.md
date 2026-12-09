# A forced helper written out in place moves every `$T` by one per named local it adds

Family: calls

**Symptom:** a `__forceinline` helper's body written out at its call sites gives the same instructions, but operand
orders far from the change flip: in `CReplay::PlayBackThisFrameInterpolation` (45f380, #2781), case 18's
`test byte ptr [eax + edx], 0x80` where the original has `[edx + eax]` (1 byte), with ScaleAll's loops written out as
`while`s in case 5. An increment `for` written out instead also leaks its loop frequency onto every block of the
function (docs/symptoms/2026-11-20-0138-an-inlined-callees-*), and the GetSlot calls stay calls (676 bytes).

**Why** (fi, the logging compiler's `commute` lines): each GetSlot flag test is `add tv1621 $T`, ranked
`(tv mod 1024) * 64` against `$T * 32` (tv1621 is 597 * 64 = 1.9540, `$T`1182 is 1182 * 32 = 1.93c0). The `$T`s are
numbered two apart in pools of 32 (630...639, 1152...1183, 1312...), and in the original only case 18's second test
falls in the third pool. Named locals are numbered ahead of the `$T`s wherever they are declared, while an inlined
helper's parameters and locals are not, so writing out the helper with `OldScale`, `i`, `First` and `Third` shifts
every `$T` by the count (six for both loops: case 15's and 17's `$T`s cross into the next pool). With the count brought
back to the helper form's (the probe's sums stored to the existing `VehicleRef`, one reference in the first loop and
none in the second), the first pool's `$T`s are the original's again, but the second pool starts at 1184, not 1152,
and the probe's term count moves `tv1621` and that start together in steps of 32 (26 terms: 1152 with tv1589), so the
helper's expansion also put 32 C2 numbers between them that no written-out form tried gives (journal
2026-11-20-2131-fi).

**Try:** when a forced helper is replaced by its text, read the `commute` lines' `$T` numbers against the old ones
first: a shift of one per added named local is this. One reference can stand for two: `xx[i] *= s; float &Third =
xx[i + 2]; xx[i + 1] *= s; Third *= s;` still works the third element's address out second.
