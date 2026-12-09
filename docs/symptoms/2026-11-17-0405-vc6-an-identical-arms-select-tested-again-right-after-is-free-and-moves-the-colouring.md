# VC6: an identical-arms `?:` whose condition is tested again right after costs no code and can move the colouring

Family: locals

**Symptom:** a VC6 draft whose remaining gap is register colouring across a path that copies a value and then tests
a flag (`RwUInt32 i = numVertices;` followed by `if (useTexCoords) { do ... } else { do ... }`), where no statement
order, scope or spelling moves the registers.

**Try:** write the copy as an identical-arms `?:` on the flag the next statement tests:
`RwUInt32 i = useTexCoords ? numVertices : numVertices;`. VC6 forwards copies through merges, so such a `?:` only
survives where a test of the same value follows (r75f's limit on #2993's rule): here the following `if (useTexCoords)`
takes the `?:`'s own test, so there is no extra compare, but the IL keeps the select's merge, which changes the
pieces. In `rxD3D9SubmitNode` (80e270) it took the SDK object's whole colouring (zero in ebx, vertices in memory,
primCount in esi): 223 -> 73 raw, 57 -> 9 with registers and slots masked. Any condition that isn't tested next
(numVertices, vertexSize, primType, primCount, vertexDecl, vertices, lockedVertices) folds back, `!useTexCoords` is
221, and declaring `i = numVertices` in each arm instead is 221 too. It is invented (identical arms), so it needs a
FAKEMATCH tag if accepted.
