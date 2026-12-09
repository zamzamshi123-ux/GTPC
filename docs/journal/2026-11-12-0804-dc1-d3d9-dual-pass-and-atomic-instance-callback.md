# The D3D9 dual pass and the atomic instance callback (dc1)

Two of the five large RenderWare driver functions that had no draft, written from the asm with the SDK's objects
(effectPipesD3D9.obj, nodeD3D9AtomicAllInOne.obj, which have the game's bytes) for the symbols and relocations.

**Done**
- `_rpMatFXD3D9AtomicMatFXDualPassRender` (812d40, 3280 bytes) matches. It's the fixed function sibling of
  `_rpMatFXD3D9VertexShaderAtomicDualRender`, and that draft's shape carried over: the same five blend-mode cases, here
  with the card's capabilities (multitexture, three blend stages, modulate 2x with a one-off ValidateDevice, multiply
  add) deciding whether the second texture goes in a stage, and `ApplyAnimTextureMatrix` inlined by VC6 at its three
  call sites. The only change it needed from the first version was the effect-type test the other way round
  (`flags != rpMATFXEFFECTDUALUVTRANSFORM` with the one-line arm first), as VC6 lays out the if's arm first.
- `D3D9AtomicDefaultInstanceCallback` (7578c0, 2432 bytes) is a draft: 0x994 bytes against 0x980, 20 runs of
  instructions apart, all the same code but for the register kept for numStreams, the order of four stack slots and
  which vertex buffer creation is laid out first (in its comment).

**Learned**
- How VC6 reaches an element of an array of structures depends on how the source names it (the new symptom file): a
  local for the array gave the original's base-plus-index read and `lea` of the element in the vertex declaration
  code, and one field read through resEntryHeader in a loop otherwise through an element pointer gave the original's
  destroy loop.
- The morph targets' verts and normals read straight through `geometry->morphTarget[n]`, with the normals in locals
  of their block, gave the original's code (index times 28 kept in a register); pointer locals for the two targets
  didn't.
- In the reinstance path the original ORs a dynamic stream's geometry flags into the usage flags, not into
  lockedSinceLastInst (it stores to the usage flags' slot, read later for the tangents' test), so the draft says that.

**Next**
- The other three: `CalculatePerturbedUVs` (8149e0), `sub_81f360` (the SDK's `_rwD3D9DecompressDXT5`) and
  `rpD3D9GenerateVertexShader` (75f0b0).
