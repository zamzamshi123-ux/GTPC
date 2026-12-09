# 2026-11-13: C3dMarkers::PlaceMarker matches, AddTrace's stack slots found (ch8)

**Done:** `C3dMarkers::PlaceMarker` (725120, 2,688 bytes) matches. It was Android's text as a starting point, about
1,280 bytes off. Read against the original it wanted, in the order found: the type tests as an early `return NULL`
(the first search loop is then laid out ahead of them), `return pMarker` for a marker that wasn't found, ARROW tested
before CONE in the roof test, the size near the camera as `fSize - fSize * 0.3f * (25.0f - fCamRange) / (25.0f - 5.0f)`,
the pulse as a sine of zero worked out at run time (`CMaths::Sin(fSizeMult)`), the alpha stored in each arm, CYLINDER2's
water test as an `if` of its own, the first arm ending with its own copy of the normal's stores and the return, and
`DEGTORAD` round the four angles (the last 14 instructions, all scheduling). No FAKEMATCH: each is what the original's
code shows, and where it differs from Android's is listed above the function.

`CBulletTraces::AddTrace` (723750) is still a draft, with every stack slot now the original's (19 normalised
instructions to 13): this build's camera-space points have y up and z forward. What's left is the order of the three
products in three of its six dot products.

**Learned:** three symptom files (2026-11-13-0539-*). For AddTrace's remainder, the commute log's last pass ranks each
term as `(mul TheCamera+N$706..714 $T+8$446)`, 32 times the higher symbol number plus 64 times the lower plus 48, in
16 bits. The original's x, z, y in Point1's up and forward products needs that point's y and z temporaries numbered
from about 672 (so that the sum wraps past 65536) or after its x, and Point2's right product (y, z, x) needs its y
numbered after its z. Here the first difference vector's y and z get 418 and 442 (numbers freed earlier), and the
others 444, 446, 512, 514, 516... in statement order. DotProduct's arguments turned round and 1 to 32 float locals
ahead don't move the numbers.

**Decided:** `return pMarker` for the failed search isn't tagged: the original returns the register there, so it's
what the code says, odd as it reads.

**Next:** AddTrace: find what numbers C2's split temporaries (the log's `$T<n>+4$<number>`), as that's all that's left.
