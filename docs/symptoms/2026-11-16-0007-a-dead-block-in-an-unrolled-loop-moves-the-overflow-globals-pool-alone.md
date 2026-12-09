# A dead block in an unrolled loop's body moves a later globals pool and nothing else

Family: floats

**Symptom:** a product's operand order needs a global's member numbered much higher (pools later) while the locals
class's split members (`$T+4`, `$T+8`) it's multiplied with stay where they are. A dead flag block ahead of the line,
at the end, or the dummy float locals of 723750's notes move both by the same pools, so the relation never changes.

**Try:** the dead block (`bool bDebug = false; if (bDebug) { ... }`) inside the body of a loop the unroller copies.
In 723750 `CBulletTraces::AddTrace`, whose first loop (`for (C = 0; C < 16; C++) if (aTraces[C].bIsUsed) NumUsed++;`)
is unrolled 16 times, each distinct dead integer statement in that body (`NumUsed = NumUsed * k + C;`, k = 0, 1,
...) opened one pool of 32 ahead of the camera's up and forward rows, which overflow the globals' first pool after the
unrolled `&aTraces + n` addresses fill it: one statement took the up row's x from $677 to $709, two to $741, eight to
$901, while the dot products' `$T` members stayed at $279 and $446-$560. Past eight the members start to move too.
The same statements at the end of the function or at its top move the rows and the y/z members together (17
statements a pool). A repeated statement adds nothing (value numbering), so each one needs its own constant.

Reads of a global's members in the dead block number them in that order in the globals' first pool:
`SizeArg = TheCamera.m_cameraMatrix.GetRight().z;` then `.y` made right.y $46 and right.z $44 (they were $54 and $55),
which turned one sum's order round on its own.

The two together, six statements in the loop and 60 at the end, matched 723750 byte for byte (FAKEMATCH #2733). The
commute lines' term hashes (`h(n) = 32n ^ n >> 11`, a term `h(first) + 2 h(second) + 48`, 16 bits, terms sorted
highest first) gave the orders of the five probes checked against it from their numbers, and with the members as they were they say the up row's
x has to be 1199 to 1476: model the sums from one log, then probe for the numbers.
