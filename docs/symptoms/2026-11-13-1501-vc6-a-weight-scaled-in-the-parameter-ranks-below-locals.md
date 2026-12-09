# VC6: a value kept in a parameter's slot may be the parameter itself, which ranks below every local

Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.

Family: floats

**Symptom:** a RenderWare (VC6) draft computes two weights into locals before a loop, and the original keeps one of
them in a parameter's stack slot. In the sums, VC6 takes that weight's product first where the original takes the
other's. The commute log shows the two products ranked by the locals' symbol numbers, and the one first referred to
later has the higher number.

**Try:** scale the parameter in place (`scale *= 255.0f;` where the draft had `scaleK = scale * 255.0f;`). Parameters
are numbered below locals ($3 here against $10), so its product now ranks below the other weight's in every sum, and the
slot is the parameter's own. `_rpD3D9VertexDeclarationInstV3dMorph` (753b60) went from 60 to 12 bytes this way (then
matched with three x-blend brackets, FAKEMATCH #2265).
