# VC6: pointers to the array elements a loop body updates can move the array's base out of its register

Family: locals

**Symptom:** under VC6 (RenderWare), a loop body that updates `arr[a]`, `arr[b]` and `arr[c]` in several blocks. Our
code keeps `arr` in one register for the whole function, while the SDK object spills it in the loop body and reloads
it before the first update. The other registers move round to fill the gap, and the last block builds the element
addresses with `lea` (`lea edx, [edx+ebx+8]; fld [edx]`). Changing statement order, scope or copies doesn't move it.

**Try:** make one pointer per element, once per iteration ahead of the code that uses them (`ta = &arr[a]; ...`), and
send every update through it (`ta->x -= t`). In `_rpD3D9VertexDeclarationInstTangent` (754e20) that alone took the
SDK's whole colouring (206 -> 26 instructions off, 94 -> 7 masked). Pointers made only in the last block, or only
inside the if blocks, give just the `lea`s (203 / 92). Tagged FAKEMATCH (#3024), as the source doesn't show it.
