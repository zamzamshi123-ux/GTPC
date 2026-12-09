# A named float passed to a call goes through its slot

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** the original pushes a float argument with `push ecx; ...; fstp [esp]`, and a split that puts the value in
a named local first (as libGTASA's rows show) gives `fstp [local]; mov ecx, [local]; push ecx`. The local then gets a
slot and references, and every 4-byte slot after it can move.

**Try:** cl 13 doesn't put a named float local on the x87 stack when its only use is a call argument (it isn't even an
x87 candidate in the logging compiler's `x87 colour` lines), so the original's `fstp [esp]` means the argument was the
expression itself. Check the same function for a site that does go through the local: in CPlane::PreRender (6c94a0)
both elevators use fAngle (store and reload) and the rudder and ailerons don't, so libGTASA's fAngle lines for those
three are mobile's text, not this build's (#2371).
