# VC6: a named local struct's count is a register candidate, an array element's is not

Family: locals

**Symptom:** a RenderWare function (VC6) builds several fixed lists in its frame, each a count followed by an array
(`{ RwUInt32 numLights; const RpLight *lights[15]; }`), and the original reloads every count from its slot at each use
(`mov eax, [esp+N]; cmp eax, 0Fh; ...; mov eax, [esp+N]; inc eax; mov [esp+N], eax`). Ours keeps some counts in
registers across a loop, and from there the colouring differs all over the function: a flag that the original keeps in
a register lives in memory, and a loop link the original keeps in memory takes the register. Seen in
`_rxD3D9VertexShaderDefaultLightingCallBack` (761170).

**Why:** VC6 treats a scalar field of a named local struct (`point.numLights`) as a range of its own, so it can get a
register, and every block that reads it counts one more range, which changes the priority of every other range live
there (each range's priority is the sum over blocks of loop weight times the number of ranges referenced in the block).
A field reached through an element of a local array (`lists[1].numLights`) is never a candidate: it is read and written
in memory, as the original does. The bytes for the field accesses are the same either way when the count stays in
memory, so only the colouring shows it.

**Try:** when the original reloads a struct field that ours keeps in a register, and the frame has several same-type
structs side by side, write them as one array of that struct (or as one struct holding them by name, which compiles the
same). In 761170 that alone took the draft from 197 to 151 instructions off (85 to 71 with registers masked) and the
flag's first-pass priority from -58 to 6; with one flag per arm and four statement forms it is 7 off, 0 masked.
