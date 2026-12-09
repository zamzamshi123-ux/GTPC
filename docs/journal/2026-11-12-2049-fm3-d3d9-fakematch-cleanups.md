# 2026-11-12: RenderWare d3d9 driver FAKEMATCH cleanups (fm3)

**Done**
- Natural form that matches (tag removed):
  - #1891 d3d9convrt.c's `D3D9ConvR8G8B8A8ToA4R4G4B4` (8009d0), `D3D9ConvR8G8B8A8ToA8R3G3B2` (800a10) and
    `D3D9ConvR8G8B8A8ToR4G4B4` (800a40): each byte cast to `RwUInt32` and the chain returned, as the SDK's own
    `RxObjSpace3DVertexSetPreLitColor` packs an `RwRGBA`. The `pixOut` local is gone. All 24 orders of the plain `int`
    chain and a cast of the whole chain stay 18 bytes off for A8R3G3B2.
- Untagged with the binary's evidence:
  - #1926 `D3D9AtomicAllInOneNode` (7575f0) and the `_rxD3D9VertexShaderAtomicAllInOneNode` draft (7582f0): the
    instancing arm runs after `RwResourcesFreeResEntry`, and the original loads `geometry->mesh` there
    (`mov edx, [edi+54h]` / `[esi+54h]`); in 7582f0 ebx still holds the header from the top when it does. A reuse of the
    `meshHeader` local can't compile to a load of the field across a call that may change it, so the source reads
    `geometry->mesh` again in that arm. Android's OpenGL node passes its local unchanged.
- Left, with comments on the issues:
  - #1915 `RwD3D9SetLight` (7fa660): 13 forms. The plain `else if (equal) return TRUE;` and `!= 0`, `== TRUE`, swapped
    arguments, `LightsCache + index`, a result local and an inverted outer test (`index < MaxNumLights` first, three
    ways) are 165 to 221 bytes off. Only an empty arm (with `!equal` or `== FALSE`) or a `goto` matches.
  - #1973 `_rxD3D9SkinInstance` (7c8d60): 7 forms. A `void **` to the header's `indexBuffer` matches, as the issue
    says; the plain Unlock through `resEntryHeader`, with or without the two header reassignments, is 663 to 719
    bytes off.

**Learned**
- docs/symptoms/2026-11-12-2049-vc6-reassociates-a-signed-or-chain-and-keeps-an-unsigned-ones-order.md
- A load of a field after a call, where the source's local would have been kept, is the source reading the field
  again: the same argument settles any "re-read" tag whose re-read sits after a call.
