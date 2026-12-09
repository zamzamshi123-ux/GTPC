# rw7: the vertex shader world sector node as a draft (#341)

`_rxD3D9VertexShaderWorldSectorAllInOneNode` (`75ea00`, nodeD3D9WorldSectorAllInOne.obj's only extern besides the node
definition) was plain asm. Written from its twins: `D3D9WorldSectorAllInOneNode` for the instancing, which is the same,
and `_rpD3D9SkinVertexShaderAtomicRender`'s draft for the vertex shader part.

- It can't match as it is: the lights' reduction loop decrements `numPointLights` with the 9044 compiler's whole-byte
  and/not/dec/xor, as in the skin draft. Besides that, privateData and `&sector->repEntry` have each other's registers.
- The original compares the material's ambient and diffuse with the last ones as integers (`mov ecx, [esp + 14h]` /
  `cmp ecx, [esi + 0Ch]`), so the draft compares their bits; with float compares cl uses the FPU.
- The private data's layout (the instance callback, then the five vertex shader callbacks) isn't in the SDK's headers,
  so its name is ours. `_rxD3D9VertexShaderConstants` (d3d9vertexshader.obj's common, 128 RwV4d at `c9b0c0`) needed an
  alias by hand for the non-matching link.

Next: `_rxD3D9VertexShaderAtomicAllInOneNode` (`7582f0`) has the same reduction loop (one `not`), so it would be a draft
for the same reason.
