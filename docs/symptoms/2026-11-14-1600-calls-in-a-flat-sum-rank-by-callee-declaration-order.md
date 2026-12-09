# Calls in a flat sum rank by their callees' declaration order, one step each

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** a flat sum of three static getter calls (`R() + G() + B()`) is called in an order that no operand order,
count or earlier call changes. CPhysical::GetLightingFromCol (5447b0) calls Blue, Red, Green.

**Try:** read the commute line. All three calls have major rank 803 and minor ranks 0x6760 + the callee's declaration
order (`803.6760 / 803.6761 / 803.6762` for Red, Green, Blue declared in that order), sorted highest first, so the
last-declared callee is called first. The step is 1 per declaration, not 32 per symbol, and the base sits far from the
0x10000 wrap, so no pad turns it. With a flat sum (libGTASA's columns), the order is set by the header's declaration order
alone: GetLightingFromCol's Blue, Red, Green needs Green declared before Red (#973, logging compiler on Physical.cpp).
