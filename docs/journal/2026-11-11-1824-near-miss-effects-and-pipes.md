# 2026-11-11: Near-miss drafts in Effects and Pipes

**Done:** eight drafts matched. `Fx_c::AddWheelSpray` (49fb30) and `CPlantMgr::Render` (5dbae0) with a sum written out
unfactored, so that cl factors it as the original does; `FxInterpInfoFloat_c::GetVal` (4a85c0) with parentheses round the first
loop's interpolation (the `fxch st(1); fstp st(0)` symptom); `sub_5d6850` (5d6850) with parentheses round the blend's products;
`Fx_c::TriggerGunshot` (4a0de0) with `Multiply3x3(offset, ...)` in place of `CVector(offset)`, offset zeroed before pMatrix is
set and pAimMat freed outside the `if (pMatrix)`; `sub_5da790` (5da790) with the ambient test as `!= 1.0f` and the scaled copy
first; `pluginEnvMatStreamReadCB` (5d9660) as Android writes it; and `D3D9GetTransScaleVector` (5d84c0), which already matched,
by compiling its caller CustomPipeRenderCB (and sub_5d8590, which it calls) outside NONMATCHING's #ifdef.

**Learned:** see `docs/symptoms/*a-factor-cl-pulls-out-itself*`. c181's `pg.py` greedy also tries removing grouping
parentheses, which can change what the code computes (it kept `a * (b + c)` turned into `a * b + c` twice): read every
"unwrap" it keeps before using it.

**Next:** `RenderHeatHaze` (18 bytes, one fld/fadd operand order in the vertex sums), `CreateParticle` (7 bytes, one load
scheduled ahead of a store), `FxEmitterBP_c::Render`, `sub_5d8590`, the two plugin copy constructors (the original pops esi
before its last store, which looks like shrink-wrapping cl 13 doesn't do), `pluginEnvMatStreamWriteCB` and
`CustomPipeRenderCB` stay drafts.
