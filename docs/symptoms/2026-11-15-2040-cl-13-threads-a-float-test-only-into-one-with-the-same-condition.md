# cl 13 threads a float test only into a later test with the same condition

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** a float clamp, a MIN or a MAX, tests the same compare (say `1.0 < x`) twice, and one path should jump
from the first test straight to the second test's arm (`test ah, 5; jnp` to the store of 1.0). Instead the original
threads that path past the second test, and ours lands on the retest. Or ours threads both paths where the original
threads one.

**Rule (read in C2, `retarget known`, 107043ad):** the optimiser looks at each block A that ends in a jcc and at each
successor S of A whose first real code (after at most one assignment, through jmps and blocks it falls into) is a
compare and a jcc. If S's compare has the same operands as A's, in either order (if they're swapped, the condition
is swapped too), and S has the SAME condition code as A's jcc, then the outcome of S on that edge is known, and the
edge goes straight to that outcome. If S's condition is the inverse of A's, this works only for integer compares. For
float compares it's refused, unless A's condition is `!=`. S must not come before A in block order, and it must be in
the same EH region. The decision doesn't depend on which way round the asm's jump ends up after layout.
The conditions come from C1's lowering of `c ? a : b` and `if`: the jump goes to the else arm on `!c`. A bare `!` at
the top of a `?:` condition is dropped by swapping the arms. So `!(1.0f < x) ? x : 1.0f` gets the same code as
`1.0f < x ? 1.0f : x`, while inside a compare such as `0.0f > (!(1.0f < x) ? x : 1.0f)` it gets the inverse. Spellings
that keep the inverse code at the top level: `!(1.0f < x) == 0`, `!= 0`, `== false`, `0 == !(...)`, `< 1`.
Tiny cases (hooked logging compiler, `thread` lines cA/cS): MAX(0, MIN(1, x)) 6/6, both paths threaded;
`0.0f > (!(1.0f < x) ? x : 1.0f) ? 0.0f : (1.0f < x ? 1.0f : x)` 3/6, refused, retest kept on both paths; the int
version of that 3/6 is threaded; retest `!(1.0f < x) == 0 ? 1.0f : x` 3/3, only the first test's jnp is threaded
(the original's shape). A retest written `x > 1.0f` is accepted (swapped operands), but cl then emits `fld x; fcomp 1.0`.

**Try:** in `CAEPedAudioEntity::Service` (4e2ee0), the retest spelled `!(1.0f < x) == 0 ? 1.0f : x` matches (tagged,
#2678). This also corrects symptom 2026-11-15-1636: `/ 1.0f` doesn't change the later clamps. They were never
threaded. `fRatio = fForwardSpeed;`, `(fForwardSpeed - 0.0f)` and the bike clamp removed all leave the same three jnp at
the retest. The masked count ignores jump displacements, so the earlier 5-masked drafts hid those 3 bytes.
