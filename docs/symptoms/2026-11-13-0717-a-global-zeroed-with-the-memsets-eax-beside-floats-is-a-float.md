# A global zeroed with the memset's `eax`, beside floats, where ours uses the zero register: it's a float

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: data

**Symptom:** after an inline `memset(..., 0, ...)` (`xor eax, eax` / `rep stosd`) the original stores `eax` to a run of
globals, and then the function's own zero register (`ebx`, `edx`) to the rest, where ours stores `eax` to fewer of them
and the zero register, or an immediate 0, to the others. Seen in `_rwD3D9RenderStateOpen` (7fcac0) and
`_rwD3D9RenderStateReset` (7fd100): the original stores `eax` to `LastMaterialDiffuse`, `LastMaterialAmbient` and
`LastMaterialAmbientSaturated`'s three floats, and `ebx` to `LastMaterialFlags` and `LastMaterialColor`; ours stored `eax`
to the three floats only.

**Seen:** under VC6 a float's `= 0.0f` took the register the memset had just zeroed and an integer's `= 0` the
function's zero register. With `LastMaterialDiffuse` and `LastMaterialAmbient` declared `RwReal` and given `0.0f`, all
five took `eax`. They were `RwUInt32` because `RwD3D9SetSurfaceProperties` (7fc4d0) compares them with a float's bits;
as floats compared through `FLOATASDWORD` on both sides and assigned `surfaceProps->diffuse` and `->ambient` directly,
that function's registers came right too (243 instructions off in rw1's table, 7 after this, then a match with its
stores in source order and a `RwReal diffuse` local in its last branch).

Which store goes ahead of the `rep stosd` says where the memset is: the scheduler moves the first store after it up,
so `LastMaterialDiffuse`, stored ahead of the `rep stosd`, comes after the `memset` in the source, not before.

**Try:** give the global the type of the others stored from the same register, and order the stores after the memset.
