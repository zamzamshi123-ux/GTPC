# An inline call's result as an argument costs the inliner 3; a local the asm copies it into doesn't

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.

Family: calls

**Symptom:** the original inlines a small operator at one site and calls it at others, and the logging compiler's
`early` at the site that differs is a few over `inlS + 5 = 14`, where the same operator inlines elsewhere in the
function with a lower `early`. The original copies one operand into a named local's stack slot right before the
inlined code. `CTaskComplexFollowPedFootsteps::ControlSubTask` (695090), the route loop's
`diff = m_PointRoute->Get(i) - lastpos;`: `operator-` scored `early=14`, a call, where the original copies the point
into `pos`'s slot (esp+28h, the slot `m_PointRoute->Add(pos)` pushes) and subtracts inline.

**Try:** `early` counts the argument expressions as well as the callee. Measured on `operator-(const CVector &, const
CVector &)` in that function, with the same callee each time:

| the call | early |
|---|---|
| `pos - lastpos` (two locals) | 11, inlined |
| `m_PointRoute->Get(i) - lastpos` (an inline getter's result, a local) | 14, called |
| `pos - pPed->GetPosition()` (a local, an inline getter's result) | 14, called |
| `pPed->GetPosition() - m_pTargetPed->GetPosition()` (two inline getters' results) | 17, called |

So each argument that is an inline function's result adds 3, and when a site is one or two over 14, an argument
assigned to a local first (`pos = m_PointRoute->Get(i); diff = pos - lastpos;`) brings it under. Look for the local in
the asm: a 12-byte copy into a named variable's slot just before the inlined arithmetic is the assignment. A
loop-local `CVector point` gives the same code in other slots, so the slot says which variable it was. Turning
`CPointRoute::Get` into a by-value return instead makes `Get` itself a call (early 15-18).
