# A common's alignment gap is the room of whatever the linker laid out before it

Family: tools

**Symptom:** with RenderWare's commons placed by rows (symptom 2026-11-20-2330), short runs of zeros with no label
stay in asm/bss between them: c9b0a8-c9b0c0 (24 bytes), c9bc24-c9bc40, c9bc64-c9bc80 (28 each), c9bcc8-c9bce0 (24)
and c9c030-c9c040 (16). Nothing reads them.

**Cause:** MS link gives every common here of 24 bytes or more a 32-byte alignment (`_rxD3D9VertexShaderConstants` at c9b0c0,
`_rxExecCtxGlobal`'s 0x18 at c9bc40, `_RwD3D9D3D9ViewTransform` at c9bc80, `_RwD3D9AdapterInformation` at c9bce0,
`Present` at c9c040), while 4- and 8-byte ones follow the one before them (`_dgGGlobals` at c9bcc0,
`_RwD3D9ZBufferDepth` at c9befc). Each gap is the alignment of the common after it.

**Try:** the gap is the room of the row before it, as a section's zeros are its slot's: `_RtAnimAnimationFreeList`,
`_rxPipelineGlobalsOffset` and `dgGGlobals` take 32 bytes, `_RwD3D9DeviceCaps` 0x140 for its 0x130. The first one
(c9b0a8) follows the C runtime's last `.bss`, a_loc.obj's 4 bytes at c9b0a4, so that library row's slot is 28.

**Order:** the SDK object's symbol table lists a file's commons in reverse of their declaration, as it does its other
externals (d3d9device.obj has `Present`, `_RwD3D9DeviceCaps`, `_RwD3D9ZBufferDepth`, `_RwD3D9AdapterInformation`,
`dgGGlobals`, `_RwD3D9D3D9ViewTransform`, ahead of `AmbientSaturated`), and the exe has them in declaration order.
