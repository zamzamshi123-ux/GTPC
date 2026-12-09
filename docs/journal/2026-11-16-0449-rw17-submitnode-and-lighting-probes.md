# 2026-11-16: rw17, volatile probes on rxD3D9SubmitNode and the vertex shader lighting callback

**Done:** `rxD3D9SubmitNode` (80e270) and `_rxD3D9VertexShaderDefaultLightingCallBack` (761170), the two RW drafts no
one else held. I compared variants with the logging VC6 against the SDK objects (rwcore's nodeD3D9SubmitNoLight.obj,
rpworld's d3d9vertexshader.obj). Neither matches. Each draft gets a note with the measurements. The code is unchanged.

**Learned:**
- 80e270: the SDK object reloads vertices from its slot at every use, even inside the index-expanding loops, so
  vertices never has a register there. A volatile vertices gives that entry, but then the zero gets no entry register
  at all. With the entry right, what's left is the switches. In the SDK object primCount is a split register range
  (esi, a store after each case, a reload on the default edge) and numVertices is in memory from the entry. No mix of
  five probes (volatile vertices, volatile primCount, `primCount = 0`, `lockedVertices = NULL`, `useTexCoords = FALSE`)
  goes below 182 raw / 82 masked.
- 761170: the SDK object keeps curLight and endLight in memory with split compares. A volatile curLight gets closest
  (180 / 73) but makes memory compares the SDK object doesn't have. Per-arm lighting locals copied into lighting are
  worse.

**Next:** both are colouring problems that need VC6's colour log (vc6spill's sphook). For 80e270, work out why the SDK
object's primCount gets a register range while ours stays in memory. For 761170, find which neighbour drops curLight
to memory before lighting's pick.
