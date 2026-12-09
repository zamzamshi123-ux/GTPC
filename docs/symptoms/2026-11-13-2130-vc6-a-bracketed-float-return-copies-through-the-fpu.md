# VC6: a float getter's bracketed return makes its inlined copy go through the FPU

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: floats

**Symptom:** RenderWare (VC6): a float read through an inlined getter and stored, unchanged, into a local or a field is
copied with `fld dword ptr [eax+8]` / `fstp dword ptr [esp+N]` in the original, where ours copies it as an integer
(`mov edx, [eax+8]` / `mov [esp+N], edx`). Everything else around it is the same.

**Seen:** `MatFXMaterialCopy` (810d20) reads the env map coefficient through `RpMatFXMaterialGetEnvMapCoefficient`.
rpmatfx.lib's own object has the `fld`/`fstp`; ours had the `mov` pair. Writing the getter's return as
`return (envMapData->coef);` gave the FPU copy (107 -> 102 instructions off the SDK object), and the getter's out-of-line
code didn't change. The bracket also adds 1 to the getter's size in VC6's inliner log (32 -> 33), so check the callers'
inline verdicts. Bracketing every return in the file changed only that function: pointer and integer returns keep their
sizes and their code.

The bracket is RWRETURN's release expansion, `#define RWRETURN(value) return(value)` (the SDK's rpdbgerr.h), which the
SDK's sources end their functions with. Android's decompiled RW code has dropped it, so its plain `return x;` doesn't
show whether the bracket was there.

**Try:** where the SDK object copies a float that comes from an inlined getter through the FPU, write that getter's
return as RWRETURN expands it, `return (x);`. A cl 13 counterpart (game code) is
docs/symptoms/2026-11-11-1435-a-getter-whose-return-is-in-parentheses-isnt-reassociated.md.
