# An inlined RwFastRealToUInt32 is an `__asm` block, so VC6 treats it as a call for memory and the x87 stack

Family: floats

**Symptom:** a VC6 function that converts floats with `RwFastRealToUInt32` reads bytes again that it just stored, or
gives a float or a local struct's members frame homes they don't need elsewhere. Or the other way round: the original
gives one float a frame home and you wonder whether a conversion, a call or an `__asm` block between its definition
and its use could be why. Seen in _rpD3D9VertexDeclarationInstWeights (752320, #2668) and
_rpD3D9VertexDeclarationInstTangent (754e20, #3024).

**Try:** read the conversion as a call. rwplcore.h's `RwFastRealToUInt32Inline` is `__asm FLD DWord Ptr[x]; __asm
FISTP DWord Ptr[res];`, and VC6 handles an `__asm` block like a call (vcv, 2026-11-25, minimal tests k1 to k7 in
`~/.cache/gtasa-pc/fm/vcv/m/asm.c`):

- It kills every value read through a pointer
  ([11-25-1407](2026-11-25-1407-vc6-has-no-type-based-aliasing-so-any-pointer-or-global-store-struct-copy-call-or-asm-block-makes-later-pointer-reads-load-again.md)):
  bytes stored before it are read again after it.
- A float computed before it, and a local struct's members, are stored to frame homes and read back after it. Every
  live float goes to memory, not just one.

So, in InstWeights, the reloads of `dst[1]` and `dst[0]` (d3d9vertexdeclaration.c:179's remainder) are natural, and
only their order is invented. And a frame home on one float with no call or `__asm` between its definition and its
use has another cause. VC6 gives a float a frame home and reads it back where (a) a call or `__asm` block comes between
its definition and its use, (b) a `volatile` forces it, or (c) the variable is assigned again later
([11-13-1331](2026-11-13-1331-vc6-a-float-stored-and-read-from-memory-beside-one-left-on-the-stack-is-one-variable-assigned-again.md)).

InstTangent's x block (d3d9vertexdeclaration.c:1581, #3024) has no call or `__asm`, and only one member at a time is
read from its home (cp.y in the x block, cp.x in the y and z blocks), so (a) is ruled out: it would send cp.x to
memory too. vcv left #3024 blocked with a measurable target. In the exe's frame cp is a whole RwV3d with homes at
`esp+3Ch` (x at 3Ch, y at 40h), then edge1 at 48h and edge2 at 54h, three contiguous 12-byte vectors. Plain code gives
edge1 3Ch, edge2 48h and cp.x alone at 54h, with no home for cp.y (29 lines off). A candidate that gives cp.y a home
without a volatile will show it first in try-func's `--frame` listing, so check that before scoring bytes.

vcf (#4138) then showed the frame order isn't a target of its own: it follows from cp.y's home, which gives cp the most
memory references
([11-25-1543 (frame)](2026-11-25-1543-vc6-orders-same-size-locals-by-memory-references-so-one-members-frame-home-can-reorder-the-whole-frame.md)).
And VC6 homes only the member defined first of two live across the test, while every readable spelling of the cross
product defines x first, so #3024 is blocked
([11-25-1543 (home)](2026-11-25-1543-vc6-homes-the-struct-member-defined-first-of-two-live-across-a-test-unless-its-also-live-past-the-join.md)).
