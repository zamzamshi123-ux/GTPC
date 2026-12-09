# A named float local holding a bare member read is a variable, not a bracket

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a FAKEMATCH bracket round a single member read through a pointer (`fStrikeDamage * (p->fMass) * k`), and
#2230's rule (a single-use named float local and a bracket are the same paren node) suggests a named local in its place.

**Try:** it doesn't carry over. In `CTaskSimpleFight::FightHitCar` (61d0b0, #2055) `float fMass = pHitCar->pHandling->fMass;`
(before the `if`, or one in each arm) stays a variable in the commute log (`mul _fMass$43941$18 1.0240 ...`) where the
bracket is `(paren [(add [(add _pHitCar$$6 #900)+0] #4)+0]) 104.084b`, and the function is off either way. Where a
local does stand in for a bracket the value is arithmetic: #1227's `start.z - (ratio * length)`, or
`WaterCreature_c::Update` (6e4670, #1188), whose `float speedInc = speed * (...) * burstRatio; speed += speedInc;` stays
a variable in the commute log but gives the same code as `speed += (speed * (...) * burstRatio);`.
