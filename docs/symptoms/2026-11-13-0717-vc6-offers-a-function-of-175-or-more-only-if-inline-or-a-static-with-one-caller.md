# VC6 offers a function of 175 or more for expansion only if it's `__inline` or a static with one caller

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: calls

**Symptom:** under RenderWare's VC6 (`/Ob2`) a function is called from everywhere and the logging VC6 has no `caller`
line for any call to it, whatever budget the callers have left. Or a static is expanded into its one caller though it's
far bigger than anything else VC6 expands.

**Seen**, in the logging VC6's `inline` and `caller` lines (sizes are the `size=` of each function's `inline` line):

- External functions of 135 to 171 called once from a scratch file's last function all had a verdict; the ones of 175
  to 196 had none. In d3d9rendst.c `_rwD3D9RenderStateVertexAlphaEnable` (174) has verdicts and
  `_rwD3D9RenderStateTextureFilter` (203) none.
- A `static` of 252 with one caller had a verdict and was expanded (`go=1`, 252 off the budget). The same body as a
  `static` with two callers had none in either, and was compiled as a function of its own.
- A `static` of 237 with two callers (d3d9rendst.c's `inlined_7fcac0`) had none; as `static __inline` it had one in both
  and was expanded in both.
- A static that's expanded everywhere has no `inline` line of its own, as it's never compiled by itself.

This narrows docs/symptoms/2026-11-13-0349-*, which says a function of 175 or more never has a verdict: that's so for an
external function, and for a static with more than one caller, unless it's `__inline`.

**Try:** when the original calls a static that VC6 expands here (rw1's `DecodeAlpha3BitLinear`, #967's five in
d3d9rendst.c), check its size and its callers first: a static with one caller is always offered, so only the caller's
budget can keep it out (2026-11-13-0349). When the original expands something big in two places, it's `__inline` or under 175.
