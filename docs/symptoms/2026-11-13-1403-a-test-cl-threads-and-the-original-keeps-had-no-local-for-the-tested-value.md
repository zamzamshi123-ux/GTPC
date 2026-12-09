# A test cl threads and the original keeps had no local for the tested value

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** `if (v == A && d == 16) ... else if (v == B && d == 32) ... else return FALSE;` in the original goes on
from a failed `d == 16` to `cmp eax, B`, though eax is known to be A there, and cl sends that jump straight to
`return FALSE`: one byte, the `jne`'s target, and the block log's only `retarget known` line. `sub_4cc5c0` (4cc5c0,
d3d9raster.c), the Z buffer case, with `pixelFormat = format & rwRASTERFORMATPIXELFORMATMASK;` tested three times.
Both tests on the local, a second local, casts, `break`s and nested or negated tests all keep the threading (ch16's
and ch19's lists).

**Try:** write the masked value out in each test, with no local: `(format & rwRASTERFORMATPIXELFORMATMASK) ==
rwRASTERFORMAT16`, as the function's other cases do. The three tests still share one register (the `and` is worked
out once), and the `retarget known` line is gone: what the optimiser knows on a path is kept for a variable, not for
an expression it finds twice. The mask written out in the two else-arm tests only is enough; in one of them only, the
threading is gone too. That alone was 62 bytes here, as the 16-bit arm's `raster->depth = 16` was then merged into
the default arm's (`merge tail n=1 lines 2682-2682 at@2684 ... kept jmp@2670`), where the original keeps both: the
default arm had `format = rwRASTERFORMAT16; raster->depth = 16;`, and with the two statements the other way round
(the depth first) there's no merge and the function matches. With the local kept and the statements turned round it's
the one byte again. So a jump the original doesn't thread is first a question of which tested values were named, and
a second difference that appears when the threading stops (a tail merged or not) is worth one more step before
giving the form up: ch19 had measured the mask worked out again as "worse (57-163 bytes)".
