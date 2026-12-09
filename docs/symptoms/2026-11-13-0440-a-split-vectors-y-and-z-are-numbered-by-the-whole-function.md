# A split vector's y and z are numbered by the whole function

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a squared distance or a sum of a vector's components comes out in the wrong order (x, z, y against the
original's z, y, x), or one component's operand order differs from the other two. The `commute` lines show the vector's
`+0` member with a low number and its `+4` and `+8` members far higher, in a later pool: `PlayerControlFighter`
(687530)'s difference is `$T+0$616`, `$T+4$709`, `$T+8$711`; `CRope::Update` (557530)'s RopeBaseSpeed is `$1672`,
`$2419`, `$2421`. Ranks are 16 bits, so the late pair can wrap below the rest: a square's rank is 96n + 48, which wraps
at n = 683; a variable's is 32n, which wraps at 2048 (and xors in n >> 11).

**Try:** first work out from the ranks how far the late numbers must move (687530: y and z 27 or more lower, or x 67 or
more higher; 557530: y and z to $405-$2045 or $2451 up). Brackets don't move them (they only renumber C2's own `tv`
temporaries, see 2026-11-13-0431); every statement of the function, before or after
the line, does, by the symbols its inlined calls and temporaries add to the later passes (deleting 557530's nine-line
matrix blend, after the line, took them from $2419 to $2234). So it's a whole-function count: look for a statement that
the original wrote with more or fewer inlined calls (a getter against a member, a vector expression against its
components), not at the line itself. A vector filled member by member (`v.x = ...; v.y = ...; v.z = ...;`) has all three
numbered in the early pass (687530's 2-player vecDesiredDirection: $20, $22, $24), one built by the constructor doesn't
(its lock-on twin: $467, $705, $707). Related, from `CPlane::PreRender` (6c94a0): a DotProduct inside `MAX`/`MIN` is
expanded once per use, each copy with its own pair of argument temporaries; the x term reads both through the bare
pointers, ranked by the pointer's number mod 8, while y and z go through computed addresses ranked by the whole number, so
only the x term turns round when a pair straddles a multiple of 8.
