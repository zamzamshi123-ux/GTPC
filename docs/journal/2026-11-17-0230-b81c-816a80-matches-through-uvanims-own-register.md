# 2026-11-17: 816a80 matches through uvAnim's own register (b81c)

**Done:** `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80) MATCHES (FAKEMATCH #2992). Its SDK object
(rpmatfx.lib's effectPipesD3D9.obj) is byte-identical to the exe, and the draft was 6 lines off it, registers only.

**What was found:**
- The `?:` route's `prefer:` lines (#2984's tie lever) give nothing to tip: at the matrix's pick its only uncoloured
  neighbours are dispatch (no preference) and the constant 6, so nothing can raise eax above ecx without code.
- Scanning #2900's 74 variant logs for uvAnim's references in the arm and call blocks found one outlier, s5's
  `uvAnim = matFXData ? P : P`: uvAnim was used in both blocks (a real range, not forwarded), its piece preferred eax
  but had eax taken by matFXData's range (still live for dualData's address), so it took ecx and the matrix took edx
  (3 masked, an extra `mov ecx, eax`).
- Reading dualData off uvAnim ends matFXData's range at the copy, so uvAnim's piece takes eax and holds it through the
  matrix load (uvAnim is read again after the call): the round robin skips eax and the matrix takes ecx. 0 lines.
- With that, the `dispatch = dispatchArg` copy is no longer needed (removed). The flags still have to be read through
  the macro (through matFXData VC6 drops the uvAnim test: 78 / 8 masked).
- Symptom 2026-11-17-0230 corrects 11-16-0322: the missing turn was never a deleted reload.

Kit: ~/.cache/gtasa-pc/helpers/b81c/ (cv.py compiles a cut copy with the logging VC6, ~5 s; blk.py prints the first
colour pass's block uses; s3-s8 specs).
