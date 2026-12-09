# A later part addressed through another base register was written through the other expression

Family: locals

**Symptom:** the original keeps a pointer to an array inside a structure (`vertexStream = &header->vertexStream[0]`)
in one register for the first part of the function, but its last loops address the same array through the
structure's own register (`lea esi, [edi+18h]`, `div [edi+18h]` where ours has `[ebp+8]`), and the pointer's register
goes to a counter there (`xor ebp, ebp; inc ebp`). Ours keeps the pointer's register to the end, the counter gets a
frame slot, and the frame's sort order is off (several slots one place out). Seen in
`_rpD3D9SkinAtomicCreateVertexBuffer` (7c9680), against its SDK object.

**Try:** write the later part through the other expression: set the pointer per pass (`vertexStream =
&header->vertexStream[n];` at the top of the loop, as the sibling D3D9AtomicDefaultInstanceCallback does) and read
the last loop's fields as `header->vertexStream[0].x`. That ends the pointer's long range where the original's ends,
so the counter takes its register and the frame sorts as the original's: 7c9680 went from 246 to 129 instructions off
(71 to 36 with registers and esp offsets masked). Read the base register of each later access in the object before
fitting slots: it tells which expression the source used there.
