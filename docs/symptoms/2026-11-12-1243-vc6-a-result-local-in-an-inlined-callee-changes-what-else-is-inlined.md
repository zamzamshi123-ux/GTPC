# VC6: a result local in an inlined callee changes what else gets inlined, though the callee's own copy doesn't change

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.

Family: calls

**Symptom:** a RenderWare draft that inlines a same-file function (static or not) which itself calls a helper, where
the original keeps some of those second-level calls out of line and VC6 inlines them (or the other way round), so
the draft is the wrong size and its registers differ throughout. The callee is matched, and stays matched whichever
way its return is written.

**What changes it:** how the callee returns, even when its own code is byte-identical either way:

- `RpGeometryDestroy` (bageomet.c) written with one result local (`RwBool result = TRUE;`, `result =
  GeometryAnnihilate(geometry);` in the last-reference arm, the decrement alone in the else, one `return result;`)
  instead of a return in each arm: `RpGeometryStreamRead` (74d190), which inlines it at eleven failures, went from
  0x5a0 bytes to 0x4fa (original 0x540) and from 236 instructions off to 55; one `GeometryAnnihilate` the original
  inlines is still a call.
- `RpMatFXMaterialSetBumpMapFrame` (rpmatfx.c) with `RpMaterial *result = material; ... return result;`:
  `MatFXMaterialCopy` (810d20), which inlines a dozen getters and setters, then calls `MatFXGetConstData` out of line
  seven times as the original does (223 -> 106 instructions off). The same local in the env map setters or the bump
  map coefficient's pushes more calls out of line (192); in the other setters and in the getters it changes nothing,
  and where the declaration goes doesn't matter, only whether there is one.

So a result local costs something in VC6's inlining budget (docs/symptoms/2026-11-12-0130-*) even when it compiles
away, and a return in each arm costs differently from one return.

**Try:** for a draft whose inlined callees' callees are inlined differently from the original, give each callee a
result local (one variant each, scored with whole-file compiles so the matched callee's own copy is checked too).
`/home/owner/.cache/gtasa-pc/helpers/rw8/autores.py <unit> <addr:sym>...` makes one variant per single-return callee
two levels down and runs them through `uv.py`. Run over every RenderWare draft (2026-11-12), it moved only these two
and, by a few instructions, `RpClumpStreamRead` (via `RpClumpDestroy` or `GeometryListDeinitialize`), the
`_rwD3D9RWSetRenderState` neighbour and `MatFXMaterialCopy` again (`RpMatFXMaterialGetEnvMapCoefficient`, 96 -> 91).
The multi-return callees need writing by hand.
