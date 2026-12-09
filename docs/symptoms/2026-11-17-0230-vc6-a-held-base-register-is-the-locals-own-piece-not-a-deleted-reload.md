# VC6: a scratch turn skipped at a held base register is the local's own piece, not a deleted reload

Family: locals

**Symptom:** a VC6 draft is one round-robin turn behind its SDK object from one load on, the load reads through a
register that holds a pointer local's value (`mov ecx, [eax]` in the object, `mov eax, [eax]` here), and the local is
a plain copy (`p = &q->member`, offset 0) read again later in the function. In the colour log the copy's block has only
the local's definition (`uses id=N _p$ refs=2`) and every read of it goes through the source's range. Corrects
[11-16-0322](2026-11-16-0322-vc6-a-missing-scratch-turn-where-the-base-register-is-held-is-a-reload-of-that-base.md),
which put the turn in a reload that some later pass deletes: no such pass is needed.

**Try:** give the local a register of its own there. VC6 forwards a plain copy into all of the local's later reads,
so the local has no piece in that block (only a use keeps a value in a register, 11-17-0130) and the load's base is the
source's range, which dies at the load and frees its register for the round robin. The merged value of an
identical-arms `?:` isn't forwarded: the local then gets a piece from the copy through the reads, and since it's live
further on, its register stays held at the load and the round robin skips it, which is the missing turn. The piece only
gets the source's register if the source's range ends at the copy, so a later read of the source in the block must go
through the local instead. In `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80, FAKEMATCH #2992) `uvAnim = matFXData
? &...uvAnim : &...uvAnim;` with `dualData` read off uvAnim matched (b81's 6 lines to 0): uvAnim's piece takes eax by
preference, dispatch edx, the matrix ecx, desc edx, the base raster eax. Only a condition VC6 can't settle keeps the
`?:` (matFXData, the arms' own base; under dispatch, desc, the textures or a NULL arm the arms fold and the copy is
forwarded again), and through matFXData the later read gives an extra `mov ecx, eax`.

**Natural form first (2026-11-18, #2992):** before an invented `?:`, read the local's source again through its
accessor instead of through the local that copied it. In 816a80 `uvAnim = &(*MATFXMATERIALGETDATA(material))->
data[rpSECONDPASS].data.uvAnim;`, the way `_rpMatFXD3D9AtomicMatFXDefaultRender` reads it, matched with the flags and
`dualData` through `matFXData` as in the fixed function dual pass: VC6 merges the loads but doesn't forward the
re-read into uvAnim's reads as it does a copy of `matFXData`, so uvAnim gets its own register, and its NULL test stays.
Order mattered: dualData assigned first matched, uvAnim first was 1377 bytes off.
