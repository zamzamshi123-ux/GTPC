# A callee whose own calls VC6 expands past what the budget allows is a __forceinline call

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.

Family: calls

**Symptom:** in a VC6 original, an inlined static's own callees are expanded too, although the exact replay (#2450)
can't give them that: a callee's calls are walked with the budget left divided by the calls left in its caller, so
with twenty calls still to come a 76-node RwD3D9SetRenderState never fits. Writing the calls out as macros makes the
static so big that later verdicts go wrong.

**Try:** the only callee VC6's C2 always expands and doesn't charge is a `__forceinline` one (a callee of 40 nodes or
less is accepted but can't hold real code). In `_rwD3D9RWSetRenderState` (7fe420) the fog type setter's four
compare-and-set stores go through a `static __forceinline` copy of RwD3D9SetRenderState's body. With the fog setter
at its natural 206, every later verdict and the function's code are the SDK object's. The helper's name is ours: a
function inlined everywhere leaves no symbol.
