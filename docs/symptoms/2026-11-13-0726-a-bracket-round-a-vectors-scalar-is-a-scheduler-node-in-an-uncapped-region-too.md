# A bracket round a vector's scalar is a scheduler node in an uncapped region too

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** the argument copies of a call that takes two vectors by value are woven into the x87 code one step off:
the original has `mov [ecx + 4], eax` ahead of `fld vecImpact.y` and `mov eax, esp` ahead of the second `fstp`, with
the same instructions. The region has 58 nodes, so it isn't a region edge (symptoms 2026-11-13-0353 and -0442).
`CPed::KillPedWithCar` (5f0360), 30 bytes, in `ApplyForce(vecImpact * (Min(...) * fImpactSpeed * Min(...)),
vecDelta * fScaleOffset, true)`.

**Try:** write the scalar product first with no brackets, `Min(...) * fImpactSpeed * Min(...) * vecImpact`. The
bracket's `#615` sits between the scalar's last `fmul` and the vector's first, and takes a place in that cycle; without
it the first `fstp` and the stores of the other argument's copy fall into cycles the way the original's do. The same
operands with the brackets kept (`(...) * vecImpact`), the offset as `fScaleOffset * vecDelta`, both arguments
wrapped in `CVector(...)` and a named vector for the offset all gave the old order: only dropping the node did. So when a float chain into a vector
operator is the only thing off in a short region, try the form with one node fewer or more before reading priorities.
