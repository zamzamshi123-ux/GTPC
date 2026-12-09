# A bracket's #615 between two fmuls loses to a load; move the bracket inside the same region

Family: floats

**Symptom:** after a call, two fmuls the source writes as `f * (Call() * f)` (or `(Call() * f) * f`) come out
`fmul; mov; mov; mov; fmul` where the original has `fmul; mov; mov; fmul; mov`. In the scheduler log the bracket's
`#615` sits between the two fmuls; when it becomes ready it competes with a `mov reg, [mem]` from the integer copy
that follows, and the load wins: a load's priority has the memory-read flag's `1 << 15` (32 height units) on top of
its height and successors, so the `#615` only wins when its height is at least 33 above the load's. Both chains run
through the same call later in the region, so moving the region's end doesn't change that margin.
`CVehicle::FlyingControl` (6d85f0), the Dodo's `fRudderForceMag * (vecAirSpeed.MagnitudeSqr() * fRudderForceMag)`:
`#615` priority 60 * 1024 against `mov eax, [edi+8]` at 67 * 1024.

**Try:** the same product with no bracket (`MagnitudeSqr() * f * f`, which libGTASA's columns 49 and 66 back there)
has no `#615`, so the second fmul (priority 101) issues ahead of the load. Removing the bracket also takes one node
out of the region, which moves an 82-node cap by one, and two temporaries out of the tv numbering, which turns
products' operand order all through the rest of the function (32 instructions off). Put ONE bracket back elsewhere
in the SAME region (for 6d85f0, eight of twelve single brackets tried in the Dodo block were exact: round the first
angle of attack's product, quotient, Magnitude call or DotProduct call, round fRudderForceMag's DotProduct call, and
round either product of the steer/attack sum; kept: `(-1.0f * DotProduct(...)) / vecAirSpeed.Magnitude()`). Brackets
round the product chain that feeds the call's argument (25-32 off) and `(-4.0f)` round a constant (no node) weren't.
The moved bracket is invented unless something backs it: tag it.
