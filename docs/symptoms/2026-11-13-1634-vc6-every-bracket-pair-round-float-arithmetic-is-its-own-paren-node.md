# VC6: every bracket pair round float arithmetic is its own paren node

Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.

Family: order

**Symptom:** a RenderWare function's integer instructions sit a place or two off among x87 ones, and a node count
explains it (docs/symptoms/2026-11-13-1532-vc6-schedules-in-regions-of-81-nodes-*), but adding a second bracket round a
bracketed product is believed to change nothing.

**Try:** count with VC6's scheduler log (docs/decompiling.md#vc6s-scheduler) rather than by rule. Measured there: in
`g = (a[0] * b) + a[1];` the product has one `#611 paren` node, in `((a[0] * b))` two and in `(((a[0] * b)))` three,
each between the `fmul` and the `fadd`; `float t = (a[0] * b); g = t + a[1];` has two (the bracket and the local);
`((a[0] * b) + a[1])` has one after the product and one after the sum. So a second bracket round float arithmetic is a
node too (the 1532 symptom's "no node" list is right for a bracket round a leaf: `(b)`, `((b))`, a first operand
`(p->x)` or `((p->x))` gave none, while `(p->y)` as `fadd`'s memory operand gave one). In `CameraSync` (7ee5a0) the
matching form's 12 extra nodes against the header's RwV3dScale/RwV3dIncrementScaled are exactly one more paren per
product, and the header's text with one more bracket pair round each product matches as its named temporaries do
(#2291).
