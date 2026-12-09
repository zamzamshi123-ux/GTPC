# A callee that only stores through a pointer parameter lets its caller drop that local's stores

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: calls

**Symptom:** a function matches by itself, but once its body is in the file, a caller that passes it a local's address
differs. Seen with `CWaterLevel::RenderHighDetailWaterTriangle_OneLayer` (6e8780). It passes `&Shading` to
`CalculateWavesForCoordinate` (6e6ef0) and sets `Shading = 0.577f` right after the call. The original keeps that store
(`mov dword ptr [esp + 88h], 3F13B646h`) and uses the constant directly. With the callee's body in the file, cl drops
the store and gives Shading BigWaves's slot: the frame is 4 bytes smaller and the function 24 bytes shorter. With the
callee in asm (declared only), the caller matches.

**Try:** cl 13 records how each function uses each pointer parameter, and callers in the same file use that record.
When the parameter is only ever the target of a store (`*pResultShading = ...;`), the caller treats the local it passed
as a plain local after the call. Use that parameter in any other way and the caller keeps the local in memory again.
In 6e6ef0, a reference local (`float &Shading = *pResultShading; Shading = ...;`) or a pointer local holding the
parameter matched both functions (FAKEMATCH #2168). Reading `*pResultShading` back also fixed the caller, but it
changed the callee's code. Copying `pNormal` or `pResultHeight` changed nothing. Only the parameter whose local the
caller writes to after the call matters. This is the other side of
2026-11-09-0651-callees-defined-in-the-file-let-addresses-stay-unescaped: there, a visible body made the original's
code. Here the original behaves as if its callee did more than store through the pointer.
