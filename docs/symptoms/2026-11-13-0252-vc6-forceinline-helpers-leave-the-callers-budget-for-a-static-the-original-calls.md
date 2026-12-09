# VC6: `__forceinline` helpers leave a caller room to inline a static the original calls

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: calls

**Symptom:** under VC6 `/O2 /G5 /Ob2` a static with one caller, which the SDK's object keeps as a function of its own
(`t`), is inlined into that caller and dropped, while the caller's other helpers, which the SDK's object has no copy of,
are `__forceinline` (a cl 13 era form). Seen in d3d9dxttex.c: `DecodeAlpha3BitLinear` (81f0c0), whose one caller is
`_rwD3D9DecompressDXT5` (81edc0), with `GetColorBlockColors`, `DecodeColorBlock` and `DecodeAlphaExplicit` `__forceinline`.
It was external for that reason, and 64 dead stores added to its body didn't keep it out of line as a static.

**Seen**, in VC6's objects for d3d9dxttex.c with `DecodeAlpha3BitLinear` static:

- helpers `__forceinline`: `DecodeAlpha3BitLinear` inlined into DXT5 and dropped, DXT5 0x5f0 bytes;
- helpers plain `static`: `DecodeAlpha3BitLinear` inlined, and `GetColorBlockColors` called from DXT3 and DXT5 instead
  (emitted, 0x1a0 bytes);
- helpers `static __inline`: the three inlined everywhere and `DecodeAlpha3BitLinear` called from DXT5 and emitted
  (0x2a0 bytes, matching), which is the SDK object's shape (no helper copies, `DecodeAlpha3BitLinear` its only static).
  Defined after DXT5, as the SDK's object orders them, it stays out of line too.

So which calls VC6 inlines depends on the cost of the others in the same caller: a `__forceinline` call adds none of it.
The same dependence shows elsewhere: in the `RpGeometryStreamRead` draft (74d190), `if (RwStreamFindChunk(...) == FALSE)`
for `if (!RwStreamFindChunk(...))`, at either of its two finds, or `!= 0` on two tests of a morph target's flags, change
which failures inline `GeometryAnnihilate` (59 instructions off to 225); in `_rwD3D9RenderStateReset` (7fd100) a cast or
a `return;` in `RwD3D9SetRenderState` changes how many `RwD3D9SetSamplerState` calls in the stage loop stay out of line.

**Try:** write a RenderWare helper the SDK's object has no copy of as `__inline` (the SDK's own form, rwplcore.h), not
`__forceinline`, and only then look at whether a static the original calls stays out of line.
