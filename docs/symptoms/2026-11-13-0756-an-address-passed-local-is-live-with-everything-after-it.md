# A local whose address goes to a call is live with everything in its scope, a hidden return temporary everywhere

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: locals

**Symptom:** the frame is a 12-byte slot bigger than the original's, or a vector temporary has a slot of its own where
the original shares one. In `sub_70fae0` (StencilShadows.cpp) `vecOrigin` and `vecTip`, passed to `operator*(const
CMatrix &, const CVector &)` near the top, are named in the `live:` list of every later vector, so neither shares a
slot; the original has them sharing with the else arm's `vecFar*`. In `CAutomobile::ProcessBuoyancy` (6a8c00) the
unused `GetSpeed` result (`$T`, one reference: the `lea` of the hidden return pointer, no store before it) is named by
every address-taken variable's list in the other arm too (both damage calculators, the events), where the original
puts it in the calculators' slot.

**Try:** give the variable a block of its own: `CVector vecLocalLight; { CVector vecOrigin(...), vecTip = ...; ...;
vecLocalLight = vecTip - vecOrigin; }` frees both slots (70fae0's frame went 12 bytes smaller than the original's, 1705
-> 1254 bytes, so the original's lifetime is in between, still open). The hidden-return temporary didn't move with a
named, copy-initialised local inside the loop either; it needs a form where the result isn't upward-exposed (open).
