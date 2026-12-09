# Address-taken locals share a slot only across sibling scopes, and an aggregate assigned rather than built costs one temporary

Family: locals

**Symptom:** libGTASA's DWARF declares a struct local (a CVector, an RwV3d) in another scope than our text, usually
at function level where we build it in a block, and moving it there changes the frame or code far from it.

**Try:** sort out which of three things the move changes (crG, logging compiler on toys, the `frame var` lines'
`live:` sets):

- **Not address-taken** (members read as floats, inline members only): the scope changes nothing. Two struct locals
  of disjoint lifetimes share a slot whether they're in sibling blocks, sequential blocks or both at function scope;
  each is live from its first store to its last use.
- **Address-taken** (passed by pointer or reference to a call that isn't inlined): two such locals are live together
  when one's scope contains the other's, and only then. Same scope or nested blocks: separate slots, whatever the
  order of their uses (`CV a` at function scope used only before a block holding `CV b`, or `b` at function scope
  declared after `a`'s block, or an outer and an inner block: `live: 0 1` each time). Sibling blocks, an `if` arm
  among them: one slot. Ints behave the same (`int a; usei(&a);` at function scope and `{ int b; usei(&b); }`
  conflict; two sibling blocks' don't). So an address-taken local at function level is live with every other
  address-taken local in the function. That's `CShadows::CastShadowEntityXYZ` (70a040): PC's `Xaxis` (passed to
  RwMatrixRotate) shares a slot with the later blocks' `center` and `collNormal`, which it can't do at the DWARF's
  function level (Shadows.cpp:3481; the frame grows by 0xc). libGTASA never uses its Xaxis (mobile has no rotate), so
  there's no form to find there (FAKEMATCH #2933 stays).
- **Assigned, not built**: `CVector v = a + b * k;` constructs the inline operator's result in `v`, where `CVector v;
  ... v = a + b * k;` makes the front end's `$T` for the result and copies it. If `v` escapes, both get slots (live
  together over the copy). If not, `v` is copy-propagated into the `$T`, which takes its place in the frame and the
  code is the same instruction for instruction, but there's one front-end temporary more, so every later `$T`'s C2
  number moves by one and whatever the numbers decide moves with it (commute order, docs/decompiling.md#symbol-numbers).

So a DWARF declaration that moves an assigned, non-escaping aggregate is a count change, and another DWARF-backed
change can pay for it. `CPointLights::RenderFogEffect` (7002d0) now matches with all of libGTASA's locals at its
scopes: `CVector EndPoint, ScreenCoors;` at function level (line 367; EndPoint assigned in the directional branch),
the DWARF's `decreaseFogTexBanding` (line 377, const 0, declared and unused) and RelX/RelY from LoopX/LoopY directly
(the DWARF has no float copies). On main d6474b4ae: ScreenCoors as a CVector alone gives the same code (loc3's 2-byte
register swap was gone); EndPoint alone moves the directional branch's RelY (`fstp`/`fld` for an `fst`); EndPoint
without fX/fY moves one `fsub` in the point light's CamDist; EndPoint, no fX/fY and decreaseFogTexBanding give the
whole file's bytes (FAKEMATCH #3489's two parts there). Before giving up on a DWARF scope that "changes the frame",
check whether the change is the frame at all, or one temporary's number, and look for the DWARF locals our text lacks
(unused ones, const_value ones) to count with.
