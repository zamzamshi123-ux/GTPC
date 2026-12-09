# Two spill slots swapped can be an operand order

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: locals

**Symptom:** two bytes differ: two values cl spills (C2's own temporaries, `tv<n>` in the listing, such as the
pointers two calls return) are stored to each other's stack slots, and everything else is the original's, the loads
included. `CPathFind::GeneratePedCreationCoors` (44e790): the two `GetCoors()` pointers of `(a.x - CentreX) * (a.x -
CentreX)` went to `[esp+10h]` and `[esp+1Ch]`, the other way round from the original. No declaration, block or count of
symbols moved them.

**Try:** check whether the loads differ too. Here only the stores did: the original reads the same slots into the same
registers, so it's the second call's pointer that it multiplies first, and the slots follow from that. The frame's
list puts the temporary whose last reference comes first ahead of the other (docs/decompiling.md#the-stack-frame), so
swapping the product's operands swaps the slots, and it reads as a frame difference when it's an operand order. The
`commute` line for the product shows the real key: `mul (paren (sub [tv223+0] _CentreX$)) 104.c396 (paren (sub
[tv218+0] _CentreX$)) 104.8396`. A value read through a temporary pointer ranks by the temporary's number modulo 4
(docs/decompiling.md#operand-order), so the count of C2's temporaries ahead of the line decides it, and that moves with
brackets in an earlier statement (docs/symptoms/2026-11-13-0431-*). `TestDistSqr = (TestDist * TestDist);` gives
`tv219` and `tv256`, and the function matches (FAKEMATCH #1766: the brackets are a measurement of what the original had
ahead of that line, not what it wrote). Brackets round `MaxRad + 30.0f` or naming or inlining TestDist gave 257/220 and
258/221, which don't.
