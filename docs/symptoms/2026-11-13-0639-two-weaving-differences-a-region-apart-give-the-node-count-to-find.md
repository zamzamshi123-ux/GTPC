# Two weaving differences a region apart give the node count to find, and a minus on the first factor has no node

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** a long block differs from the original only in how a few integer instructions are woven round x87 ones, at
two places about 80 instructions apart, and the logging compiler shows two capped regions there (symptoms
2026-11-13-0353 and -0442). `CWeaponEffects::Render` (742cf0): the triangle loop's last `fadd`/`fstp` against
`mov eax, [ScreenCoords.z]`, and `mov eax, RwEngineInstance` against `add esp`/`push 1` after the second blend call.

**Try:** work out where the original's region edge is from each difference, before searching. Instructions the
original keeps in order and ours hoists are on the far side of its edge: the original's `fld/fadd/fstp` ahead of the
`mov eax` put its first edge 3 nodes later than ours, and `call; add esp; push 1 | mov eax; push 20` put its second
edge 3 later too, so the second region's count was right and the first had three `#615`s too many (20, wanted 17).
Then look for a form that's the same in every line. Here each of the six lines was `-((r + inc) * Sin(...))`, one
`#615` for the bracket under the minus; `-(r + inc) * Sin(...)` emits the same `fmul`, `fchs` (cl moves the minus out
of the product) with no node, which is 6 fewer, and the angle as `DEGTORAD(i * 120.0f + 15.0f)` has the macro's outer
bracket, one node per distinct angle, 3 more: 17, and both places match. Any three of the six minus signs moved alone
match too, which is how the count was confirmed, but isn't a form anyone would write. The inline `sinf` leaves two
nodes after each `fsin`, the same through `CMaths::Sin` or called directly.

The same reading on the co-op arrow's second triangle (its last pushes woven two instructions early) gave an edge 2
nodes earlier in the original: two more `#615`s, which are the brackets round the first triangle's offsets when they're
scaled, `((fTempPedCos + fTempPedSin * 0.5f) * TEST_EXTRA_TRI_SIZE) * 0.8f` in both lines that lacked them, as the
other two lines and Android's four have. Single brackets elsewhere in the block (the screen-size products, the first
triangle's sums) moved the edge and changed more code, so they could be ruled out one at a time.
