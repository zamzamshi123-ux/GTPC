# 2026-11-13: rw2, rpmatfx.c's MatFXMaterialCopy and MatFXMaterialStreamRead: the inline arithmetic, no code change

Task: the next of rw1's RenderWare drafts that differ in inlining, with the logging VC6's inliner lines (PR #2117).
Claimed `MatFXMaterialCopy` (810d20) and `MatFXMaterialStreamRead` (811410) on #382.

**Done**
- Read both drafts' logs and worked out what the original's calls need. Nothing in the code changed: the findings are
  at the top of `MatFXMaterialCopy`'s comment.
- `MatFXMaterialCopy` is 450, so it has the least budget, 1000. It expands `MatFXMaterialGetData` and eighteen getters
  and setters; the original expands the `MatFXGetData`/`MatFXGetConstData` inside six of them and calls it from twelve.
  As written (both helpers 82, `RpMatFXMaterialSetBumpMapFrame` 43 with rw8's result local) VC6 gets seventeen right
  and calls the last one's, with 74 left for 82.
- With braces round the `return` in both helpers' `if` (84) and `RpMatFXMaterialSetBumpMapFrame` returning `material`
  with no result local (38, so free), all of them come out as the original's, with the same twenty calls and 0x414
  bytes against 0x430. But 174 instructions are then off by this pass's count, where the form in the source has 105:
  the frame is 0x30 against 0x34, `srcMaterial` is in `ebp` for the original's `edi`, and the env map coefficient is
  copied with a `mov` for the original's `fld`/`fstp`. Not kept for that reason.
- `MatFXMaterialStreamRead` in that form has 93 left at `RpMatFXMaterialSetDualBlendModes` (65), which the original
  calls, and calls `MatFXGetData` three times among five setters for the original's two.

**Decided**
- Not to commit the form with the right calls while it's further off in instructions: it's written down as the one
  to start from, as rw8's result local is what the registers currently lean on and it's the less natural of the two.

**Next**
- From the braces form: the extra frame slot, and what makes the original copy the coefficient through the x87 stack.
- `MatFXMaterialStreamRead`: one more `MatFXGetData` expanded would leave 9 at `RpMatFXMaterialSetDualBlendModes`;
  `RpMatFXMaterialSetEnvMapTexture`'s needs 578 before it and has 548, and `RpMatFXMaterialSetBumpMapCoefficient`'s
  has 83 for 84.
